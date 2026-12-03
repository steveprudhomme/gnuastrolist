# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build fixed, reproducible LaTeX manuals from local DITA maps; never compile."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

if __package__:
    from ._local_output import reject_links
else:
    from _local_output import reject_links

ROOT = Path(__file__).absolute().parents[1]
REPOSITORY = "https://github.com/steveprudhomme/gnuastrolist/blob/main/"
OUTPUTS = ("docs/latex/manuel-fr.tex", "docs/latex/manuel-en.tex", "docs/latex/manifest.json")
FONTS = "src/gnu_astrolist/data/fonts/"
ESCAPES = {
    "\\": r"\textbackslash{}", "#": r"\#", "$": r"\$", "%": r"\%",
    "&": r"\&", "_": r"\_", "{": r"\{", "}": r"\}",
    "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


def escape_tex(text: str) -> str:
    """Escape data, never interpreting a source string as TeX."""
    if any(ord(char) < 32 and char not in "\n\r\t" for char in text):
        raise ValueError("Caractère de contrôle interdit dans le manuel")
    return "".join(ESCAPES.get(char, char) for char in text)


def prose_tex(text: str) -> str:
    """Allow visible slash-separated prose to wrap without changing link targets."""
    return escape_tex(text).replace("/", r"/\allowbreak{}")


def code_tex(text: str) -> str:
    """Encode every character, including fake environment terminators, as a glyph."""
    escape_tex(text)  # Validate control characters as well as ordinary prose.
    lines = []
    for line in text.replace("\r\n", "\n").replace("\r", "\n").expandtabs(4).split("\n"):
        glyphs = []
        for char in line:
            if char == " ":
                glyphs.append(r"\hspace*{0.32em}\allowbreak{}")
            else:
                glyphs.append(f'\\char"{ord(char):04X}{{}}\\allowbreak{{}}')
        lines.append(r"\noindent " + ("".join(glyphs) or r"\mbox{}") + r"\par")
    return "\n".join(lines)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


@dataclass
class Topic:
    path: str
    node: ET.Element
    group: str


class Sources:
    """Constrain inputs to regular files in this source copy, rejecting linked parents."""

    def __init__(self, root: Path):
        self.root = root.absolute()
        reject_links(self.root)
        self.inputs: dict[str, bytes] = {}

    def path(self, name: str) -> Path:
        if Path(name).is_absolute() or "\\" in name or ":" in name:
            raise ValueError("Chemin de source non relatif au dépôt")
        path = self.root / name
        reject_links(path)
        resolved = path.resolve()
        if self.root.resolve() not in resolved.parents:
            raise ValueError("Source hors du dépôt")
        return path

    def read(self, name: str) -> bytes:
        path = self.path(name)
        if not path.is_file():
            raise ValueError(f"Source absente ou non ordinaire : {name}")
        data = path.read_bytes()
        if name in self.inputs and self.inputs[name] != data:
            raise ValueError(f"Source modifiée pendant la génération : {name}")
        self.inputs[name] = data
        return data

    def xml(self, name: str) -> ET.Element:
        data = self.read(name)
        if len(data) > 8 * 1024 * 1024:
            raise ValueError("Source XML trop grande")
        if re.search(br"<!\s*ENTITY\b|<!DOCTYPE[^>]*\[", data, re.I):
            raise ValueError("Déclaration d'entité XML interdite")
        # ElementTree does not resolve the external DITA DOCTYPE or make network calls.
        return ET.fromstring(data)

    def relative(self, current: str, href: str) -> tuple[str, str]:
        parts = urlsplit(href)
        if parts.scheme or parts.netloc or parts.query:
            raise ValueError("Référence locale invalide")
        name = (Path(current).parent / unquote(parts.path)).as_posix() if parts.path else current
        path = self.path(name)
        return path.resolve().relative_to(self.root.resolve()).as_posix(), unquote(parts.fragment)


def load_topics(sources: Sources, language: str) -> list[Topic]:
    topics = []
    for folder in ("dita", "man"):
        name = f"docs/{folder}/manual-{language}.ditamap"
        node = sources.xml(name)
        if node.tag != "map":
            raise ValueError("Carte DITA attendue")
        found = []

        def walk(element: ET.Element, group: str = "") -> None:
            for child in element:
                if child.tag == "title":
                    continue
                if child.tag == "topichead":
                    walk(child, child.get("navtitle", ""))
                elif child.tag == "topicref":
                    path, fragment = sources.relative(name, child.get("href", ""))
                    if fragment or not path.endswith(".dita"):
                        raise ValueError("Référence de rubrique DITA invalide")
                    topic = sources.xml(path)
                    if topic.tag != "topic" or topic.find("title") is None or topic.find("body") is None:
                        raise ValueError("Rubrique DITA incomplète")
                    actual_language = topic.get("{http://www.w3.org/XML/1998/namespace}lang", "")
                    if actual_language.split("-")[0] != language:
                        raise ValueError("Langue de rubrique incohérente")
                    found.append(Topic(path, topic, group))
                    if len(child):
                        walk(child, group)
                else:
                    raise ValueError(f"Élément de carte non pris en charge : {child.tag}")

        walk(node, "Commandes" if language == "fr" else "Commands")
        if not found:
            raise ValueError(f"La carte {name} ne contient aucune rubrique")
        topics.extend(found)
    if len({t.path for t in topics}) != len(topics):
        raise ValueError("Rubriques répétées dans les cartes")
    return topics


def anchor(path: str, identifier: str) -> str:
    return "a" + digest((path + "#" + identifier).encode())[:24]


class Renderer:
    def __init__(self, sources: Sources, topics: list[Topic], images: list[dict], language: str):
        self.sources = sources
        self.language = language
        self.ids = {t.path: {e.get("id") for e in t.node.iter() if e.get("id")} for t in topics}
        self.images = {entry["source"]: entry for entry in images}
        if len(self.images) != len(images):
            raise ValueError("Source d'image répétée")
        self.used_images: set[str] = set()
        self.ordered_depth = 0

    def mixed(self, element: ET.Element, current: str) -> str:
        result = prose_tex(element.text or "")
        for child in element:
            result += self.render(child, current) + prose_tex(child.tail or "")
        return result

    def link(self, element: ET.Element, current: str) -> str:
        href = element.get("href", "")
        text = self.mixed(element, current) or escape_tex(href)
        parts = urlsplit(href)
        if parts.scheme:
            if parts.scheme not in {"https", "http", "mailto"}:
                raise ValueError("Schéma de lien non pris en charge")
            target = href
        else:
            path, fragment = self.sources.relative(current, href)
            self.sources.read(path)
            if path in self.ids:
                identifier = fragment.split("/")[-1] if fragment else ""
                if identifier and identifier not in self.ids[path]:
                    raise ValueError(f"Ancre DITA absente : {href}")
                return r"\hyperlink{" + anchor(path, identifier) + "}{" + text + "}"
            target = REPOSITORY + quote(path, safe="/")
            if fragment:
                target += "#" + quote(fragment, safe="/")
        return r"\href{" + escape_tex(target) + "}{" + text + "}"

    def image(self, element: ET.Element, current: str) -> str:
        path, fragment = self.sources.relative(current, element.get("href", ""))
        if fragment or path not in self.images:
            raise ValueError(f"Conversion PNG absente : {path}")
        record = self.images[path]
        expected = "docs/latex/assets/" + Path(path).stem + ".png"
        if record.get("output") != expected or not re.fullmatch(r"[A-Za-z0-9_-]+\.png", Path(expected).name):
            raise ValueError("Destination PNG invalide")
        raw = self.sources.read(path)
        source_data = raw.replace(b"\r\n", b"\n") if path.endswith(".svg") else raw
        image = self.sources.read(expected)
        if digest(source_data) != record.get("source_sha256") or digest(image) != record.get("output_sha256"):
            raise ValueError(f"Empreinte d'image périmée : {path}")
        if not image.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("Image PNG attendue")
        alt = element.find("alt")
        if alt is None or not "".join(alt.itertext()).strip():
            raise ValueError("Texte alternatif requis")
        self.used_images.add(path)
        label = "Description de l'image : " if self.language == "fr" else "Image description: "
        return (
            "\n\\par\\medskip\n\\begin{center}\n"
            + r"\includegraphics[width=\linewidth,height=0.70\textheight,keepaspectratio]{assets/"
            + Path(expected).name + "}\n\\end{center}\n"
            + "{\\small " + escape_tex(label) + self.mixed(alt, current) + "\\par}\n"
        )

    def table(self, element: ET.Element, current: str) -> str:
        rows = list(element)
        if not rows or any(row.tag not in {"sthead", "strow"} for row in rows):
            raise ValueError("Tableau DITA simple attendu")
        count = len(rows[0])
        if not 1 <= count <= 10 or any(len(row) != count for row in rows):
            raise ValueError("Largeurs de tableau incohérentes")
        column = r">{\raggedright\arraybackslash}p{\dimexpr(\linewidth-" + str(2*count)
        column += r"\tabcolsep-" + str(count+1) + r"\arrayrulewidth)/" + str(count) + r"\relax}"
        result = "\n{\\small\n\\setlength{\\tabcolsep}{4pt}\n\\begin{longtable}{|"
        result += "|".join([column] * count) + "|}\n\\hline\n"
        for index, row in enumerate(rows):
            cells = []
            for cell in row:
                if cell.tag != "stentry":
                    raise ValueError("Cellule DITA attendue")
                content = self.mixed(cell, current)
                cells.append((r"\bfseries " if row.tag == "sthead" else "") + content)
            line = " & ".join(cells) + r" \\ \hline" + "\n"
            result += line
            if index == 0 and row.tag == "sthead":
                result += "\\endfirsthead\n\\hline\n" + line + "\\endhead\n"
        return result + "\\end{longtable}\n}\n"

    def render(self, element: ET.Element, current: str) -> str:
        tag = element.tag
        if tag == "p":
            return self.mixed(element, current) + "\n\n"
        if tag == "ph":
            style = element.get("outputclass", "")
            if style in {"code", "command"}:
                if len(element):
                    raise ValueError("Code en ligne avec balisage non pris en charge")
                return "{\\ttfamily " + code_tex(element.text or "").replace(r"\noindent ", "").replace(r"\par", "") + "}"
            if style not in {"", "strong", "em"}:
                raise ValueError(f"Style non pris en charge : {style}")
            command = r"\textbf" if style == "strong" else r"\textit" if style == "em" else ""
            return command + "{" + self.mixed(element, current) + "}"
        if tag == "pre":
            if len(element):
                raise ValueError("Bloc de code avec balisage non pris en charge")
            return "\n\\par\\smallskip\n{\\footnotesize\\ttfamily\\raggedright\\setlength{\\parskip}{0pt}\n" + code_tex(element.text or "") + "\n}\\smallskip\n"
        if tag == "xref":
            return self.link(element, current)
        if tag == "image":
            return self.image(element, current)
        if tag == "simpletable":
            return self.table(element, current)
        if tag == "section":
            style = element.get("outputclass", "heading-level-2")
            match = re.fullmatch(r"heading-level-([2-6])", style)
            if not match:
                raise ValueError("Niveau de titre non pris en charge")
            title = element.find("title")
            if title is None:
                raise ValueError("Titre de section absent")
            level = min(int(match[1])-2, 2)
            command = ("section", "subsection", "subsubsection")[level]
            result = r"\hypertarget{" + anchor(current, element.get("id", "")) + "}{}\n"
            result += "\\" + command + "{" + escape_tex("".join(title.itertext())) + "}\n"
            return result + "".join(self.render(child, current) for child in element if child.tag != "title")
        if tag in {"ul", "ol"}:
            environment = "itemize" if tag == "ul" else "enumerate"
            result = "\n\\begin{" + environment + "}\n"
            if tag == "ol":
                style = element.get("outputclass", "start-1")
                if not re.fullmatch(r"start-[1-9][0-9]*", style):
                    raise ValueError("Début de liste invalide")
                self.ordered_depth += 1
                if self.ordered_depth > 4:
                    raise ValueError("Liste numérotée trop profonde")
                if style != "start-1":
                    counter = ("enumi", "enumii", "enumiii", "enumiv")[self.ordered_depth-1]
                    result += "\\setcounter{" + counter + "}{" + str(int(style[6:])-1) + "}\n"
            try:
                for child in element:
                    if child.tag != "li":
                        raise ValueError("Élément de liste attendu")
                    result += "\\item " + self.mixed(child, current) + "\n"
            finally:
                if tag == "ol":
                    self.ordered_depth -= 1
            return result + "\\end{" + environment + "}\n"
        if tag == "dl":
            result = "\n\\begin{description}\n"
            for entry in element:
                if entry.tag != "dlentry" or len(entry) != 2 or entry[0].tag != "dt" or entry[1].tag != "dd":
                    raise ValueError("Définition DITA non prise en charge")
                # A brace group protects brackets in literal option names.
                result += "\\item[{" + self.mixed(entry[0], current) + "}] " + self.mixed(entry[1], current) + "\n"
            return result + "\\end{description}\n"
        raise ValueError(f"Élément DITA non pris en charge : {tag}")


PREAMBLE = r"""% Generated by scripts/build_manual_tex.py. Edit DITA/editorial sources instead.
\documentclass[12pt,a4paper]{report}
\usepackage[margin=25mm]{geometry}
\usepackage{fontspec}
\setmainfont{DejaVuSans.ttf}[Path=../../src/gnu_astrolist/data/fonts/,BoldFont=DejaVuSans-Bold.ttf,ItalicFont=DejaVuSans.ttf,ItalicFeatures={FakeSlant=0.18},BoldItalicFont=DejaVuSans-Bold.ttf,BoldItalicFeatures={FakeSlant=0.18}]
\setsansfont{DejaVuSans.ttf}[Path=../../src/gnu_astrolist/data/fonts/,BoldFont=DejaVuSans-Bold.ttf]
\setmonofont{DejaVuSans.ttf}[Path=../../src/gnu_astrolist/data/fonts/,BoldFont=DejaVuSans-Bold.ttf]
\usepackage{graphicx,array,longtable}
\usepackage[unicode,hidelinks]{hyperref}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\setlength{\emergencystretch}{4em}
\setlength{\LTleft}{0pt}
\setlength{\LTright}{0pt}
\renewcommand{\arraystretch}{1.2}
\setcounter{tocdepth}{1}
% DejaVu Sans needs space for section 11.20 and three-digit page numbers.
\makeatletter
\renewcommand{\@pnumwidth}{3em}
\renewcommand{\@tocrmarg}{4em}
% Keep report.cls chapter styling, with room between two digits and the title.
\renewcommand*\l@chapter[2]{%
  \ifnum \c@tocdepth >\m@ne
    \addpenalty{-\@highpenalty}%
    \vskip 1.0em \@plus\p@
    \setlength\@tempdima{2.8em}%
    \begingroup
      \parindent \z@ \rightskip \@pnumwidth
      \parfillskip -\@pnumwidth
      \leavevmode \bfseries
      \advance\leftskip\@tempdima
      \hskip -\leftskip
      #1\nobreak\hfil
      \nobreak\hb@xt@\@pnumwidth{\hss #2\kern-\p@\kern\p@}\par
      \penalty\@highpenalty
    \endgroup
  \fi}
\renewcommand*\l@section{\@dottedtocline{1}{1.5em}{3.8em}}
\makeatother
\pagestyle{plain}
"""


def build(sources: Sources) -> dict[str, bytes]:
    project = tomllib.loads(sources.read("pyproject.toml").decode())
    version = project["project"]["version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Version de projet non canonique")
    for name in ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "LICENSE_DEJAVU.txt"):
        sources.read(FONTS + name)
    sources.read("scripts/build_manual_tex.py")
    image_manifest = json.loads(sources.read("docs/latex/assets/sources.json"))
    if image_manifest.get("schema_version") != 1 or not isinstance(image_manifest.get("images"), list):
        raise ValueError("Inventaire d'images invalide")
    result = {}
    manuals = {}
    for language in ("fr", "en"):
        topics = load_topics(sources, language)
        renderer = Renderer(sources, topics, image_manifest["images"], language)
        records = []
        dates = []
        chapters = []
        for topic in topics:
            title = "".join(topic.node.find("title").itertext())
            metadata = [dict(item.attrib) for item in topic.node.findall("./prolog/metadata/othermeta")]
            records.append({"source": topic.path, "title": title, "group": topic.group, "metadata": metadata})
            dates.extend(item["content"] for item in metadata if item.get("name") == "man-date")
            chapter = "\\chapter{" + escape_tex(title) + "}\n"
            chapter += r"\hypertarget{" + anchor(topic.path, "") + "}{}\n"
            chapter += r"\hypertarget{" + anchor(topic.path, topic.node.get("id", "")) + "}{}\n"
            source_url = REPOSITORY + quote(topic.path, safe="/")
            label = "Source de la rubrique" if language == "fr" else "Topic source"
            chapter += r"{\small \href{" + escape_tex(source_url) + "}{" + label + "}"
            if topic.group:
                chapter += " — " + escape_tex(topic.group)
            chapter += "\\par}\n"
            body = topic.node.find("body")
            if body.text and body.text.strip():
                raise ValueError("Texte direct du corps DITA non pris en charge")
            chapter += "".join(renderer.render(child, topic.path) for child in body)
            chapters.append(chapter)
        if not dates or any(not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day) for day in dates):
            raise ValueError("Date d'édition canonique absente")
        for day in dates:
            date.fromisoformat(day)
        edition = max(dates)
        title = "GNU Astrolist — Manuel utilisateur" if language == "fr" else "GNU Astrolist — User manual"
        note = (
            "L'interface actuelle est en français. Les coordonnées sont des prévisions, sans garantie de pointage. "
            "Cette mise en page ne prouve aucune conformité WCAG, PDF/UA ou ISO."
            if language == "fr" else
            "The current interface is French. Coordinates are predictions, without a pointing guarantee. "
            "This layout proves no WCAG, PDF/UA, or ISO conformance."
        )
        content = PREAMBLE + "\\hypersetup{pdftitle={" + escape_tex(title) + "},pdfauthor={GNU Astrolist}}\n"
        if language == "fr":
            content += "\\renewcommand{\\contentsname}{Sommaire}\n\\renewcommand{\\chaptername}{Chapitre}\n"
        content += "\\begin{document}\n\\raggedright\n\\title{" + escape_tex(title) + "}\n"
        content += "\\author{GNU Astrolist}\n\\date{Version " + escape_tex(version) + " — " + edition + "}\n\\maketitle\n"
        licence_label = "Licence originale des polices DejaVu" if language == "fr" else "Original DejaVu font licence"
        licence_url = REPOSITORY + FONTS + "LICENSE_DEJAVU.txt"
        content += escape_tex(note) + "\n\\par\\href{" + escape_tex(licence_url) + "}{" + licence_label + "}\n"
        content += "\\tableofcontents\n" + "\n".join(chapters) + "\n\\end{document}\n"
        # Literal code spaces are macros by this point; trim only source-layout whitespace.
        content = "\n".join(line.rstrip(" \t") for line in content.split("\n"))
        name = f"docs/latex/manuel-{language}.tex"
        result[name] = content.encode()
        manuals[language] = {"version": version, "edition": edition, "chapters": records, "images": sorted(renderer.used_images)}
    manifest = {
        "schema_version": 1, "generator": "scripts/build_manual_tex.py", "manuals": manuals,
        "input_sha256": {name: digest(data.replace(b"\r\n", b"\n") if name.endswith((".py", ".toml", ".dita", ".ditamap", ".json", ".svg", ".txt")) else data)
                         for name, data in sorted(sources.inputs.items())},
        "output_sha256": {name: digest(data) for name, data in sorted(result.items())},
    }
    result[OUTPUTS[2]] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    return result


def export(root: Path, *, check: bool = False) -> None:
    sources = Sources(root)
    outputs = build(sources)
    previous = {}
    for name in OUTPUTS:
        path = sources.path(name)
        if path.exists() and not path.is_file():
            raise ValueError("Sortie non ordinaire")
        previous[name] = path.read_bytes() if path.exists() else None
    if check:
        stale = [name for name in OUTPUTS if previous[name] != outputs[name]]
        if stale:
            raise ValueError("Export LaTeX périmé : " + ", ".join(stale))
        return
    staged = []
    try:
        for name in OUTPUTS:
            target = sources.path(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            reject_links(target.parent)
            descriptor, temporary = tempfile.mkstemp(prefix=".manual-", suffix=".tmp", dir=target.parent)
            staged.append((name, Path(temporary)))
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(outputs[name])
                stream.flush()
                os.fsync(stream.fileno())
        for name, temporary in staged:
            for source, original in sources.inputs.items():
                if sources.read(source) != original:
                    raise ValueError("Source modifiée pendant la publication")
            target = sources.path(name)
            if (target.read_bytes() if target.exists() else None) != previous[name]:
                raise ValueError("Sortie modifiée pendant la publication")
            os.replace(temporary, target)
    finally:
        for _, temporary in staged:
            temporary.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Générer les deux manuels LaTeX depuis les cartes DITA locales.")
    parser.add_argument("--check", action="store_true", help="Comparer sans écrire les sources TeX et le manifeste.")
    arguments = parser.parse_args(argv)
    try:
        export(ROOT, check=arguments.check)
    except (OSError, ValueError, ET.ParseError, KeyError, TypeError) as error:
        print(f"Export LaTeX refusé : {error}", file=sys.stderr)
        return 2
    print("Manuels LaTeX et manifeste : OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
