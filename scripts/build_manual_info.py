# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Render the shared DITA publication map as Texinfo, without invoking a compiler."""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import tomllib
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

if __package__:
    from ._local_output import publish_json as publish_text
    from ._local_output import reject_links
    from .manual_sources import ManualTopic, collect_topics, safe_source, source_target
else:
    from _local_output import publish_json as publish_text
    from _local_output import reject_links
    from manual_sources import ManualTopic, collect_topics, safe_source, source_target

ROOT = Path(__file__).absolute().parents[1]
REPOSITORY = "https://github.com/steveprudhomme/gnuastrolist/blob/main/"


def escape(text: str) -> str:
    """Keep source data literal, including text that resembles Texinfo commands."""
    if any(ord(char) < 32 and char not in "\n\r\t" for char in text):
        raise ValueError("Caractère de contrôle interdit dans Texinfo")
    return text.replace("\r\n", "\n").replace("\r", "\n").replace("@", "@@").replace("{", "@{").replace("}", "@}")


def argument(text: str) -> str:
    # Commas separate macro arguments; the macro itself must not come from the source.
    return escape(text).replace(",", "@comma{}")


def node_name(path: str, identifier: str) -> str:
    return "n-" + hashlib.sha256((path + "#" + identifier).encode()).hexdigest()[:24]


@dataclass
class Heading:
    name: str
    title: str
    level: int
    element: ET.Element
    children: list[Heading] = field(default_factory=list)


class Renderer:
    def __init__(self, root: Path, topics: list[ManualTopic], language: str):
        self.root = root
        self.topics = {topic.path: topic for topic in topics}
        self.language = language
        self.headings: dict[tuple[str, str], Heading] = {}
        self.targets: dict[tuple[str, str], str] = {}
        self.chapters = []
        for topic in topics:
            title = topic.node.find("title")
            body = topic.node.find("body")
            if title is None or body is None:
                raise ValueError(f"Rubrique incomplète : {topic.path}")
            chapter = Heading(node_name(topic.path, topic.node.get("id", "")), "".join(title.itertext()), 0, topic.node)
            self.chapters.append(chapter)
            self.targets[topic.path, ""] = chapter.name
            for element in topic.node.iter():
                identifier = element.get("id")
                if identifier:
                    self.targets[topic.path, identifier] = node_name(topic.path, identifier)
            stack = [(0, chapter)]

            def sections(parent: ET.Element) -> None:
                for element in parent:
                    if element.tag != "section":
                        continue
                    match = re.fullmatch(r"heading-level-([2-4])", element.get("outputclass", "heading-level-2"))
                    title = element.find("title")
                    identifier = element.get("id")
                    if not match or title is None or not identifier:
                        raise ValueError("Section sans titre, identifiant ou niveau pris en charge")
                    requested_level = int(match[1]) - 1
                    while len(stack) > 1 and stack[-1][0] >= requested_level:
                        stack.pop()
                    # A skipped Markdown heading level still has its nearest actual parent.
                    level = min(requested_level, stack[-1][1].level + 1)
                    heading = Heading(node_name(topic.path, identifier), "".join(title.itertext()), level, element)
                    stack[-1][1].children.append(heading)
                    self.headings[topic.path, identifier] = heading
                    stack.append((requested_level, heading))
                    sections(element)

            sections(body)

    @staticmethod
    def menu(headings: list[Heading]) -> str:
        if not headings:
            return ""
        lines = ["@menu"]
        for heading in headings:
            # Labels must not introduce Texinfo menu separators, even for a literal '::'.
            label = " ".join(heading.title.replace(":", " — ").split()) or heading.name
            lines.append("* " + escape(label) + ": " + heading.name + ".")
        return "\n".join(lines) + "\n@end menu\n\n"

    def mixed(self, element: ET.Element, current: str) -> str:
        value = escape(element.text or "")
        for child in element:
            value += self.render(child, current) + escape(child.tail or "")
        return value

    def link(self, element: ET.Element, current: str) -> str:
        href = element.get("href", "")
        if not href or any(char.isspace() for char in href):
            raise ValueError("Adresse de lien vide ou contenant des espaces")
        parts = urlsplit(href)
        label = self.mixed(element, current) or escape(href)
        label = label.replace(",", "@comma{}")
        if parts.scheme:
            if parts.scheme not in {"https", "http", "mailto"}:
                raise ValueError("Protocole de lien interdit")
            return "@uref{" + argument(href) + "," + label + "}"
        target = source_target(self.root, current, href) if parts.path else current
        safe_source(self.root, target)
        if target in self.topics:
            fragment = unquote(parts.fragment)
            if "/" in fragment:
                topic_id, fragment = fragment.split("/", 1)
                if topic_id != self.topics[target].node.get("id"):
                    raise ValueError("Identifiant de rubrique du renvoi incohérent")
            name = self.targets.get((target, fragment))
            if name is None:
                raise ValueError(f"Renvoi DITA introuvable : {href}")
            return "@ref{" + name + ",," + label + "}"
        url = REPOSITORY + quote(target, safe="/")
        if parts.fragment:
            url += "#" + quote(unquote(parts.fragment), safe="/")
        return "@uref{" + argument(url) + "," + label + "}"

    def render(self, element: ET.Element, current: str) -> str:
        rendered = self._render(element, current)
        identifier = element.get("id")
        if identifier and element.tag != "section":
            rendered = "@anchor{" + self.targets[current, identifier] + "}\n" + rendered
        return rendered

    def _render(self, element: ET.Element, current: str) -> str:
        tag = element.tag
        if tag == "p":
            return self.mixed(element, current) + "\n\n"
        if tag == "ph":
            style = element.get("outputclass", "")
            command = {"code": "code", "command": "code", "strong": "strong", "em": "emph", "": ""}.get(style)
            if command is None:
                raise ValueError(f"Style DITA non pris en charge : {style}")
            value = self.mixed(element, current)
            return "@" + command + "{" + value + "}" if command else value
        if tag == "pre":
            if len(element):
                raise ValueError("Balisage dans un bloc de code non pris en charge")
            content = escape(element.text or "")
            return "\n@example\n" + content + ("" if content.endswith("\n") else "\n") + "@end example\n\n"
        if tag == "xref":
            return self.link(element, current)
        if tag == "image":
            href = element.get("href", "")
            path = source_target(self.root, current, href)
            safe_source(self.root, path)
            alt = element.find("alt")
            if alt is None or not "".join(alt.itertext()).strip():
                raise ValueError("Description textuelle de l'image requise")
            label = "Description de l'image : " if self.language == "fr" else "Image description: "
            source_label = "Source de l'image" if self.language == "fr" else "Image source"
            return ("\n" + label + self.mixed(alt, current) + "\n\n@uref{"
                    + argument(REPOSITORY + quote(path, safe="/")) + "," + source_label + "}\n\n")
        if tag == "section":
            heading = self.headings[current, element.get("id", "")]
            result = "\n@node " + heading.name + "\n@" + ("chapter", "section", "subsection", "subsubsection")[heading.level]
            result += " " + escape(heading.title) + "\n\n" + self.menu(heading.children)
            for child in element:
                if child.tag != "title":
                    result += self.render(child, current) + escape(child.tail or "")
            return result
        if tag in {"ul", "ol"}:
            environment = "itemize" if tag == "ul" else "enumerate"
            start = "@bullet"
            if tag == "ol":
                match = re.fullmatch(r"start-([1-9][0-9]*)", element.get("outputclass", "start-1"))
                if not match:
                    raise ValueError("Début de liste invalide")
                start = match[1]
            result = "\n@" + environment + " " + start + "\n"
            for item in element:
                if item.tag != "li":
                    raise ValueError("Élément de liste attendu")
                result += "@item\n" + self.mixed(item, current) + "\n"
            return result + "@end " + environment + "\n\n"
        if tag == "simpletable":
            rows = list(element)
            if not rows or not 1 <= len(rows[0]) <= 10:
                raise ValueError("Tableau vide ou trop large")
            columns = len(rows[0])
            fraction = str((10000 // columns) / 10000)
            result = "\n@multitable @columnfractions " + " ".join([fraction] * columns) + "\n"
            for index, row in enumerate(rows):
                if row.tag not in {"sthead", "strow"} or len(row) != columns or (row.tag == "sthead" and index != 0):
                    raise ValueError("Lignes de tableau incohérentes")
                if any(cell.tag != "stentry" for cell in row):
                    raise ValueError("Cellule de tableau attendue")
                command = "@headitem " if row.tag == "sthead" else "@item "
                result += command + " @tab ".join(self.mixed(cell, current) for cell in row) + "\n"
            return result + "@end multitable\n\n"
        if tag == "dl":
            result = "\n@table @asis\n"
            for item in element:
                if item.tag != "dlentry" or len(item) != 2 or item[0].tag != "dt" or item[1].tag != "dd":
                    raise ValueError("Liste de définitions non prise en charge")
                term = self.mixed(item[0], current)
                if "\n" in term:
                    raise ValueError("Terme de définition sur plusieurs lignes")
                result += "@item " + term + "\n" + self.mixed(item[1], current) + "\n"
            return result + "@end table\n\n"
        raise ValueError(f"Élément DITA non pris en charge : {tag}")


def render_manual(root: Path, language: str) -> str:
    """Return a complete UTF-8 Texinfo document; no writes, processes, or network."""
    if language not in {"fr", "en"}:
        raise ValueError("Langue non prise en charge")
    root = Path(root).absolute()
    reject_links(root)
    root = root.resolve()
    topics = collect_topics(root, language)
    renderer = Renderer(root, topics, language)
    version = tomllib.loads(safe_source(root, "pyproject.toml").decode("utf-8"))["project"]["version"]
    title = "GNU Astrolist — Manuel utilisateur" if language == "fr" else "GNU Astrolist — User manual"
    result = "@c Generated from DITA publication sources; do not edit this file.\n"
    result += "@documentencoding UTF-8\n@documentlanguage " + language + "\n"
    result += "@setfilename gnu-astrolist-" + language + ".info\n@settitle " + escape(title) + "\n\n"
    result += "@node Top\n@top " + escape(title) + "\n\nVersion " + escape(str(version)) + "\n\n"
    result += ("L'interface actuelle est en français. Ce manuel ne prouve aucune conformité d'accessibilité ni précision de pointage.\n\n"
               if language == "fr" else
               "The current interface is French. This manual proves neither accessibility conformance nor pointing accuracy.\n\n")
    result += renderer.menu(renderer.chapters)
    for topic, chapter in zip(topics, renderer.chapters, strict=True):
        result += "\n@node " + chapter.name + "\n@chapter " + escape(chapter.title) + "\n\n"
        if topic.group:
            result += escape(topic.group) + "\n\n"
        label = "Source de la rubrique" if language == "fr" else "Topic source"
        result += "@uref{" + argument(REPOSITORY + quote(topic.path, safe="/")) + "," + label + "}\n\n"
        result += renderer.menu(chapter.children)
        body = topic.node.find("body")
        if body.text and body.text.strip():
            raise ValueError("Texte direct du corps DITA non pris en charge")
        for element in body:
            result += renderer.render(element, topic.path) + escape(element.tail or "")
    return result + "\n@bye\n"


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Convertir la carte DITA de publication en Texinfo, sans compilation.")
    parser.add_argument("--language", choices=("fr", "en"), required=True)
    parser.add_argument("--output", type=Path, help="Fichier .texi sous local/, dans un dossier parent existant.")
    parser.add_argument("--overwrite", action="store_true", help="Remplacer explicitement une sortie existante.")
    args = parser.parse_args(argv)
    try:
        if args.output is not None and args.output.suffix != ".texi":
            raise ValueError("La sortie doit porter le suffixe .texi")
        content = render_manual(ROOT, args.language)
        if args.output is None:
            if args.overwrite:
                raise ValueError("--overwrite exige --output")
            print(content, end="")
        else:
            # This shared helper publishes UTF-8 text atomically; it does not parse JSON.
            sources = [ROOT / "pyproject.toml", ROOT / f"docs/publication/manual-{args.language}.ditamap"]
            for topic in collect_topics(ROOT, args.language):
                sources.append(ROOT / topic.path)
                for element in topic.node.iter():
                    href = element.get("href")
                    if href and not urlsplit(href).scheme:
                        sources.append(ROOT / source_target(ROOT, topic.path, href))
            publish_text(ROOT, args.output, content, overwrite=args.overwrite, sources=sources)
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError) as error:
        print(f"Export Texinfo refusé : {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
