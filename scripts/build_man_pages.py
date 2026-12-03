# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Render the fixed bilingual man pages from structured DITA, without network."""

from __future__ import annotations

import argparse
import os
import stat
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

if __package__:
    from ._local_output import reject_links
else:
    from _local_output import reject_links

ROOT = Path(__file__).resolve().parents[1]
COMMANDS = ("gnu-astrolist", "gnu-astrolist-cache")
LANGUAGES = {"fr": "fr-CA", "en": "en"}
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
PROFILE_ATTRIBUTES = {
    "topic": {"id", XML_LANG}, "map": {"id", XML_LANG}, "title": set(),
    "prolog": set(), "metadata": set(), "othermeta": {"name", "content"},
    "topicref": {"href", "format"}, "body": set(), "section": {"id"},
    "p": set(), "pre": {XML_SPACE}, "ph": {"outputclass"}, "dl": set(),
    "dlentry": set(), "dt": set(), "dd": set(),
}
HEADINGS = {
    "fr": ("NOM", "SYNOPSIS", "DESCRIPTION", "OPTIONS", "EXEMPLES", "FICHIERS",
           "CODE DE SORTIE", "DIAGNOSTICS", "LIMITES", "VOIR AUSSI", "AUTEURS", "LICENCE"),
    "en": ("NAME", "SYNOPSIS", "DESCRIPTION", "OPTIONS", "EXAMPLES", "FILES",
           "EXIT STATUS", "DIAGNOSTICS", "LIMITATIONS", "SEE ALSO", "AUTHORS", "LICENSE"),
}


def read_regular(path: Path) -> bytes:
    reject_links(path)
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError(f"Fichier ordinaire requis : {path}")
    return path.read_bytes()


def parse_xml(data: bytes, kind: str) -> ET.Element:
    text = data.decode("utf-8")
    declaration = (
        f'<!DOCTYPE {kind} PUBLIC "-//OASIS//DTD DITA 1.3 Base '
        f'{"Topic" if kind == "topic" else "Map"}//EN" '
        f'"{"basetopic" if kind == "topic" else "basemap"}.dtd">'
    )
    if declaration not in text or "<!ENTITY" in text.upper():
        raise ValueError("Déclaration DITA Base 1.3 requise; entités personnalisées interdites")
    # ElementTree reads no external DTD. Only the fixed declaration is accepted.
    text = text.replace(declaration, "", 1)
    if "<!DOCTYPE" in text.upper():
        raise ValueError("Déclaration externe supplémentaire interdite")
    node = ET.fromstring(text)
    if node.tag != kind:
        raise ValueError(f"Racine XML attendue : {kind}")
    for item in node.iter():
        allowed = PROFILE_ATTRIBUTES.get(item.tag)
        if allowed is None or set(item.attrib) - allowed:
            raise ValueError("Élément ou attribut hors du profil DITA pris en charge")
        if item.tag not in {"p", "pre", "ph", "dt", "title"}:
            if item.text and item.text.strip():
                raise ValueError("Texte hors des blocs documentaires")
            if any(child.tail and child.tail.strip() for child in item):
                raise ValueError("Texte hors des blocs documentaires")
    return node


def roff_text(text: str) -> str:
    if any(ord(char) < 32 and char not in "\n\t" for char in text):
        raise ValueError("Caractère de contrôle interdit dans le manuel")
    escaped = text.replace("\\", r"\e").replace("-", r"\-")
    # A leading dot or apostrophe is a roff request unless explicitly protected.
    return "\n".join(r"\&" + line if line.startswith((".", "'")) else line
                     for line in escaped.split("\n"))


def inline(node: ET.Element) -> str:
    parts = [node.text or ""]
    for child in node:
        if child.tag != "ph" or len(child):
            raise ValueError("Contenu en ligne non pris en charge")
        parts.extend((child.text or "", child.tail or ""))
    return "".join(parts)


def block(node: ET.Element) -> list[str]:
    if node.tag == "p":
        return [roff_text(inline(node))]
    if node.tag == "pre" and not len(node):
        return [".nf", roff_text(node.text or ""), ".fi"]
    if node.tag == "dl":
        rendered = []
        for entry in node:
            if entry.tag != "dlentry" or [child.tag for child in entry] != ["dt", "dd"]:
                raise ValueError("Entrée de définition DITA incorrecte")
            term, definition = entry
            label = inline(term)
            if '"' in label or "\n" in label:
                raise ValueError("Libellé de définition invalide")
            rendered.extend((".TP", '.B "' + roff_text(label) + '"'))
            if not len(definition):
                raise ValueError("Description d'option absente")
            for index, paragraph in enumerate(definition):
                if paragraph.tag != "p":
                    raise ValueError("Description d'option : paragraphes requis")
                if index:
                    rendered.append(".PP")
                rendered.extend(block(paragraph))
        return rendered
    raise ValueError(f"Bloc DITA non pris en charge : {node.tag}")


def render_topic(data: bytes, command: str, language: str) -> bytes:
    topic = parse_xml(data, "topic")
    if topic.get("id") != f"man-{language}-{command}" or topic.get(XML_LANG) != LANGUAGES[language]:
        raise ValueError("Identité ou langue de la rubrique incorrecte")
    if [child.tag for child in topic] != ["title", "prolog", "body"]:
        raise ValueError("Structure de rubrique inattendue")
    metadata = topic.findall("prolog/metadata/othermeta")
    values = {item.get("name"): item.get("content") for item in metadata}
    expected = {"man-command": command, "man-section": "1", "man-date": values.get("man-date"),
                "man-language": language}
    if values != expected or len(metadata) != len(expected):
        raise ValueError("Métadonnées man incorrectes")
    revision_date = values["man-date"]
    if not isinstance(revision_date, str) or date.fromisoformat(revision_date).isoformat() != revision_date:
        raise ValueError("Date man ISO canonique requise : YYYY-MM-DD")
    body = topic.find("body")
    sections = list(body) if body is not None else []
    if tuple(section.findtext("title") for section in sections) != HEADINGS[language]:
        raise ValueError("Sections du manuel absentes ou incorrectes")
    output = [".\\\" SPDX-FileCopyrightText: 2026 Steve Prud'Homme",
              r'.\" SPDX-License-Identifier: GPL-3.0-or-later',
              r'.\" Generated from DITA; edit the .dita source, not this file.',
              f'.TH {command.upper()} 1 "{values["man-date"]}" "GNU Astrolist" "GNU Astrolist"']
    for section in sections:
        if section.tag != "section":
            raise ValueError("Section DITA requise")
        title = section.findtext("title")
        output.append(f'.SH "{title}"')
        for index, node in enumerate(list(section)[1:]):
            if index and node.tag != "dl":
                output.append(".PP")
            output.extend(block(node))
    return ("\n".join(output) + "\n").encode("utf-8")


def reconstruction(root: Path) -> tuple[dict[Path, bytes], dict[Path, bytes]]:
    """Read only the six fixed sources; return four fixed targets and snapshots."""
    root = root.absolute()
    reject_links(root)
    base = root / "docs" / "man"
    sources, outputs = {}, {}
    for language, xml_language in LANGUAGES.items():
        path = base / f"manual-{language}.ditamap"
        sources[path] = read_regular(path)
        mapping = parse_xml(sources[path], "map")
        if mapping.get("id") != f"manual-{language}" or mapping.get(XML_LANG) != xml_language:
            raise ValueError("Identité ou langue de la carte incorrecte")
        if [child.tag for child in mapping] != ["title", "topicref", "topicref"]:
            raise ValueError("La carte doit contenir exactement deux rubriques")
        refs = mapping.findall("topicref")
        if [item.get("href") for item in refs] != [f"{language}/{name}.dita" for name in COMMANDS]:
            raise ValueError("Chemins de rubrique inattendus")
        for command in COMMANDS:
            source = base / language / f"{command}.dita"
            sources[source] = read_regular(source)
            target = base / language / "man1" / f"{command}.1"
            reject_links(target)
            if target.exists() and not stat.S_ISREG(target.stat().st_mode):
                raise ValueError("Sortie man non ordinaire")
            outputs[target] = render_topic(sources[source], command, language)
    return outputs, sources


def build(root: Path = ROOT, *, check: bool = False) -> bool:
    outputs, sources = reconstruction(root)
    snapshots = {path: read_regular(path) if path.exists() else None for path in outputs}
    changed = {path: data for path, data in outputs.items() if snapshots[path] != data}
    if check:
        return not changed
    staged = []
    try:
        # Stage every page before replacing any page. Publication is atomic per file.
        for target, content in changed.items():
            reject_links(target)
            target.parent.mkdir(parents=True, exist_ok=True)
            reject_links(target)
            descriptor, name = tempfile.mkstemp(prefix=".man-", suffix=".tmp", dir=target.parent)
            temporary = Path(name)
            staged.append((target, temporary))
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(content)
                stream.flush()
                os.fsync(stream.fileno())
            if target.exists():
                temporary.chmod(stat.S_IMODE(target.stat().st_mode))
        for target, temporary in staged:
            for source, original in sources.items():
                if read_regular(source) != original:
                    raise ValueError("Source modifiée pendant la reconstruction")
            reject_links(target)
            current = read_regular(target) if target.exists() else None
            if current != snapshots[target]:
                raise ValueError("Sortie modifiée pendant la reconstruction")
            os.replace(temporary, target)
    finally:
        for _, temporary in staged:
            temporary.unlink(missing_ok=True)
    return True


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Reconstruire les quatre pages man depuis DITA, hors réseau")
    parser.add_argument("--check", action="store_true", help="comparer sans aucune écriture")
    args = parser.parse_args(argv)
    try:
        if not build(check=args.check):
            print("Pages man absentes ou différentes des sources DITA", file=sys.stderr)
            return 1
    except (OSError, ValueError, ET.ParseError) as exc:
        print(f"Reconstruction man refusée : {exc}", file=sys.stderr)
        return 2
    print("Pages man conformes aux sources DITA" if args.check else "Pages man reconstruites depuis DITA")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
