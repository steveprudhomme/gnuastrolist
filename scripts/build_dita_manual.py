# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Reconstruct generic DITA 1.3 Base topics from canonical bilingual Markdown."""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import re
import stat
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

if __package__:
    from ._local_output import reject_links
else:
    from _local_output import reject_links

ROOT = Path(__file__).resolve().parents[1]
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
UTF8_TEXT_SUFFIXES = {".md", ".svg", ".json", ".py", ".txt"}
SOURCES = (
    "README.md", "INSTALL.md", "docs/TUTORIEL.md", "docs/PARAMETRES.md",
    "docs/SATELLITES.md", "docs/SEESTAR.md", "docs/ASTEROIDS.md", "docs/COMETS.md",
    "docs/CATALOG_UPDATES.md", "docs/CACHE.md", "docs/METEO.md", "docs/EXPORTS.md",
    "docs/ARCHITECTURE.md", "docs/DEPANNAGE.md", "docs/GUIDE_UTILISATEUR.md",
)
GROUPS = {
    "tutorial": ("Apprendre", "Learn", ("docs/TUTORIEL.md",)),
    "how-to": ("Réaliser une tâche", "Do a task", (
        "INSTALL.md", "docs/SEESTAR.md", "docs/CATALOG_UPDATES.md", "docs/CACHE.md",
        "docs/EXPORTS.md")),
    "reference": ("Vérifier un détail", "Check a detail", (
        "docs/PARAMETRES.md", "docs/SATELLITES.md", "docs/ASTEROIDS.md", "docs/COMETS.md",
        "docs/GUIDE_UTILISATEUR.md")),
    "explanation": ("Comprendre", "Understand", (
        "README.md", "docs/METEO.md", "docs/ARCHITECTURE.md")),
    "troubleshooting": ("Dépanner par symptôme", "Troubleshoot by symptom", (
        "docs/DEPANNAGE.md",)),
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_file(root: Path, path: Path) -> bytes:
    """Inspect lexical paths before resolution and refuse special files."""
    reject_links(path)
    if not path.is_relative_to(root) or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Path outside project: {path}")
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError(f"Expected ordinary file: {path}")
    data = path.read_bytes()
    if path.suffix.lower() in UTF8_TEXT_SUFFIXES or path.name == "LICENSE":
        # Git normally supplies LF through .gitattributes. Canonicalise known
        # UTF-8 text too, so local copies with CRLF have identical input hashes.
        return data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n").encode("utf-8")
    return data


def slug(text: str) -> str:
    """GitHub-style heading anchor for the Markdown subset used here."""
    text = re.sub(r"[^\w\- ]", "", text.lower(), flags=re.UNICODE)
    return text.replace(" ", "-")


def plain(tokens) -> str:
    return "".join(t.content for t in tokens if t.type in {"text", "code_inline"})


def headings(tokens) -> tuple[str, dict[int, str], dict[str, str]]:
    title = ""
    positions: dict[int, str] = {}
    anchors: dict[str, str] = {}
    counts: dict[str, int] = {}
    for index, token in enumerate(tokens):
        if token.type != "heading_open":
            continue
        label = plain(tokens[index + 1].children or [])
        if token.tag == "h1":
            if title or index != 0:
                raise ValueError("Each source must start with exactly one level-1 title")
            title = label
        base = slug(label)
        count = counts.get(base, 0)
        counts[base] = count + 1
        anchor = base + (f"-{count}" if count else "")
        identifier = f"s-{anchor}"
        positions[index] = identifier
        anchors[anchor] = identifier
    if not title:
        raise ValueError("Missing level-1 title")
    return title, positions, anchors


def add_text(element: ET.Element, content: str) -> None:
    if len(element):
        element[-1].tail = (element[-1].tail or "") + content
    else:
        element.text = (element.text or "") + content


def check_tables(tokens, text: str) -> None:
    """Reject ragged tables before the parser can pad or drop cells."""
    lines = text.splitlines()
    expected = None
    for token in tokens:
        if token.type == "table_open":
            expected = None
        elif token.type == "tr_open":
            line = lines[token.map[0]].strip()
            cells = [""]
            index = 0
            while index < len(line):
                character = line[index]
                if character == "\\" and index + 1 < len(line):
                    cells[-1] += line[index:index + 2]
                    index += 2
                    continue
                if character == "|":
                    cells.append("")
                else:
                    cells[-1] += character
                index += 1
            if not cells[0].strip():
                cells.pop(0)
            if cells and not cells[-1].strip():
                cells.pop()
            if expected is None:
                expected = len(cells)
            if len(cells) != expected:
                raise ValueError("Ragged Markdown table would lose or invent cells")


def relative_path(path: Path, start: Path) -> str:
    return Path(os.path.relpath(path, start)).as_posix()


class Converter:
    def __init__(self, root: Path):
        self.root = root.absolute()
        self.output = self.root / "docs/dita"
        self.parser = MarkdownIt("commonmark").enable("table")
        # Parse every link, including unsafe schemes, so our policy rejects them
        # explicitly instead of silently exporting their Markdown as plain text.
        self.parser.validateLink = lambda href: True
        self.documents: dict[Path, dict] = {}
        self.inputs: dict[Path, bytes] = {}
        for language in ("fr", "en"):
            for name in SOURCES:
                relative = Path(name if language == "fr" else name[:-3] + ".en.md")
                source = self.root / relative
                data = safe_file(self.root, source)
                self.inputs[source] = data
                tokens = self.parser.parse(data.decode("utf-8"))
                check_tables(tokens, data.decode("utf-8"))
                title, positions, anchors = headings(tokens)
                identifier = f"topic-{language}-{Path(name).stem.lower()}"
                self.documents[source] = {
                    "source": relative.as_posix(), "tokens": tokens, "title": title,
                    "positions": positions, "anchors": anchors, "id": identifier,
                    "language": language, "output": self.output / language / (Path(name).stem + ".dita"),
                }

    def link(self, href: str, source: Path, *, image=False) -> dict[str, str]:
        parts = urlsplit(href)
        if parts.scheme:
            if image or parts.scheme not in {"https", "http", "mailto"}:
                raise ValueError(f"Unsupported remote link: {href}")
            return {"href": href, "scope": "external", "format": "html"}
        if parts.netloc or parts.query or "\\" in parts.path:
            raise ValueError(f"Unsupported local link: {href}")
        target = Path(os.path.abspath(source.parent / unquote(parts.path))) if parts.path else source
        data = safe_file(self.root, target)
        self.inputs[target] = data
        document = self.documents[source]
        fragment = unquote(parts.fragment)
        if target in self.documents and not image:
            dest = self.documents[target]
            address = relative_path(dest["output"], document["output"].parent)
            address += "#" + dest["id"]
            if fragment:
                if fragment not in dest["anchors"]:
                    raise ValueError(f"Unknown heading: {href} in {source}")
                # H1 maps to the topic, not to a duplicated section.
                if dest["anchors"][fragment] != dest["positions"][0]:
                    address += "/" + dest["anchors"][fragment]
            return {"href": address, "format": "dita"}
        if fragment and target.suffix == ".md":
            _, _, anchors = headings(self.parser.parse(data.decode("utf-8")))
            if fragment not in anchors:
                raise ValueError(f"Unknown source heading: {href}")
        address = relative_path(target, document["output"].parent)
        if parts.fragment:
            address += "#" + parts.fragment
        if image:
            if parts.fragment:
                raise ValueError("Image fragments are not supported")
            return {"href": address}
        return {"href": address, "format": "markdown" if target.suffix == ".md" else
                (target.suffix.lstrip(".") or "text"), "scope": "local"}

    def inline(self, parent: ET.Element, tokens, source: Path) -> None:
        stack = [parent]
        for token in tokens:
            kind = token.type
            if kind == "text":
                add_text(stack[-1], token.content)
            elif kind in {"softbreak", "hardbreak"}:
                if kind == "hardbreak":
                    ET.SubElement(stack[-1], "ph", {"outputclass": "hardbreak"}).text = "\n"
                else:
                    add_text(stack[-1], "\n")
            elif kind == "code_inline":
                ET.SubElement(stack[-1], "ph", {"outputclass": "code"}).text = token.content
            elif kind in {"strong_open", "em_open"}:
                stack.append(ET.SubElement(stack[-1], "ph", {"outputclass": kind[:-5]}))
            elif kind in {"strong_close", "em_close", "link_close"}:
                if len(stack) == 1:
                    raise ValueError("Unbalanced inline markup")
                stack.pop()
            elif kind == "link_open":
                attrs = self.link(token.attrGet("href"), source)
                if token.attrGet("title"):
                    raise ValueError("Link titles need an explicit supported conversion")
                stack.append(ET.SubElement(stack[-1], "xref", attrs))
            elif kind == "image":
                alt = plain(token.children or [])
                if not alt.strip():
                    raise ValueError(f"Missing image alternative text: {source}")
                if token.attrGet("title"):
                    raise ValueError("Image titles need an explicit supported conversion")
                element = ET.SubElement(stack[-1], "image", self.link(
                    token.attrGet("src"), source, image=True))
                ET.SubElement(element, "alt").text = alt
            else:
                raise ValueError(f"Unsupported inline Markdown: {kind} in {source}")
        if len(stack) != 1:
            raise ValueError("Unbalanced inline markup")

    def topic(self, source: Path, document: dict) -> ET.Element:
        language = "fr-CA" if document["language"] == "fr" else "en"
        topic = ET.Element("topic", {"id": document["id"], XML_LANG: language})
        title = ET.SubElement(topic, "title")
        self.inline(title, document["tokens"][1].children or [], source)
        prolog = ET.SubElement(topic, "prolog")
        metadata = ET.SubElement(prolog, "metadata")
        ET.SubElement(metadata, "othermeta", {"name": "source", "content": document["source"]})
        ET.SubElement(metadata, "othermeta", {"name": "source-sha256", "content": digest(self.inputs[source])})
        body = ET.SubElement(topic, "body")
        stack = [body]
        tokens = document["tokens"]
        index = 3  # The first heading became the topic title.
        in_header = False
        while index < len(tokens):
            token = tokens[index]
            kind = token.type
            if kind == "heading_open":
                if len(stack) != 1:
                    raise ValueError("Headings inside lists or tables are not supported")
                section = ET.SubElement(body, "section", {
                    "id": document["positions"][index], "outputclass": "heading-level-" + token.tag[1:]})
                self.inline(ET.SubElement(section, "title"), tokens[index + 1].children or [], source)
                stack = [section]
                index += 3
                continue
            if kind in {"fence", "code_block"}:
                attrs = {XML_SPACE: "preserve", "outputclass": "codeblock"}
                if token.info:
                    attrs["outputclass"] += " language-" + re.sub(r"\s+", "-", token.info.strip())
                ET.SubElement(stack[-1], "pre", attrs).text = token.content
            elif kind == "inline":
                self.inline(stack[-1], token.children or [], source)
            elif kind in {"thead_open", "thead_close", "tbody_open", "tbody_close"}:
                in_header = kind == "thead_open"
            elif kind.endswith("_open"):
                tags = {"paragraph_open": "p", "bullet_list_open": "ul", "ordered_list_open": "ol",
                        "list_item_open": "li", "table_open": "simpletable", "tr_open": "strow",
                        "th_open": "stentry", "td_open": "stentry"}
                if kind not in tags:
                    raise ValueError(f"Unsupported Markdown block: {kind} in {source}")
                tag = "sthead" if kind == "tr_open" and in_header else tags[kind]
                attrs = {}
                if kind == "ordered_list_open":
                    attrs["outputclass"] = f"start-{token.attrGet('start') or 1}"
                if token.attrGet("style"):
                    attrs["outputclass"] = token.attrGet("style").replace(":", "-").replace(" ", "")
                stack.append(ET.SubElement(stack[-1], tag, attrs))
            elif kind.endswith("_close"):
                if len(stack) <= 1:
                    raise ValueError(f"Unbalanced block: {kind}")
                stack.pop()
            else:
                raise ValueError(f"Unsupported Markdown block: {kind} in {source}")
            index += 1
        if len(stack) != 1:
            raise ValueError("Unbalanced Markdown blocks")
        return topic

    def plan(self) -> dict[Path, bytes]:
        outputs = {}
        records = []
        for source, document in self.documents.items():
            data = serialise(self.topic(source, document), "topic")
            outputs[document["output"]] = data
            records.append({"source": document["source"], "source_sha256": digest(self.inputs[source]),
                            "topic": document["output"].relative_to(self.output).as_posix(),
                            "topic_id": document["id"], "topic_sha256": digest(data)})
        for language in ("fr", "en"):
            element = ET.Element("map", {"id": f"manual-{language}", XML_LANG:
                                        "fr-CA" if language == "fr" else "en"})
            ET.SubElement(element, "title").text = "GNU Astrolist — " + (
                "manuel" if language == "fr" else "manual")
            for name, (french, english, members) in GROUPS.items():
                group = ET.SubElement(element, "topichead", {"navtitle": french if language == "fr"
                                                          else english, "outputclass": name})
                for member in members:
                    source = self.root / (member if language == "fr" else member[:-3] + ".en.md")
                    document = self.documents[source]
                    ET.SubElement(group, "topicref", {"href": relative_path(document["output"], self.output),
                                  "format": "dita", "navtitle": document["title"], "outputclass": name})
            outputs[self.output / f"manual-{language}.ditamap"] = serialise(element, "map")
        manifest = {"schema_version": 1, "dita_version": "1.3 Base Edition",
                    "text_input_hashing": {"encoding": "UTF-8", "newlines": "LF",
                                           "suffixes": sorted(UTF8_TEXT_SUFFIXES), "names": ["LICENSE"]},
                    "parser": {"name": "markdown-it-py", "version": importlib.metadata.version("markdown-it-py")},
                    "topics": records, "maps": ["manual-fr.ditamap", "manual-en.ditamap"],
                    "inputs": {path.relative_to(self.root).as_posix(): digest(data)
                               for path, data in sorted(self.inputs.items())}}
        outputs[self.output / "manifest.json"] = (json.dumps(
            manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
        validate_xml(outputs)
        return outputs


def serialise(element: ET.Element, kind: str) -> bytes:
    # Do not indent mixed content: indentation can change command or prose text.
    public = "Topic" if kind == "topic" else "Map"
    system = "basetopic.dtd" if kind == "topic" else "basemap.dtd"
    header = ('<?xml version="1.0" encoding="UTF-8"?>\n'
              f'<!DOCTYPE {kind} PUBLIC "-//OASIS//DTD DITA 1.3 Base {public}//EN" "{system}">\n')
    return header.encode("utf-8") + ET.tostring(element, encoding="utf-8") + b"\n"


def validate_xml(outputs: dict[Path, bytes]) -> None:
    """Check IDs and generated internal links; this is not DTD validation."""
    identifiers: dict[Path, set[str]] = {}
    documents = {}
    topic_ids = set()
    for path, data in outputs.items():
        if path.suffix not in {".dita", ".ditamap"}:
            continue
        element = ET.fromstring(data)
        documents[path] = element
        ids = [node.attrib["id"] for node in element.iter() if "id" in node.attrib]
        if len(ids) != len(set(ids)) or element.attrib["id"] in topic_ids:
            raise ValueError(f"Duplicate XML identifier: {path}")
        topic_ids.add(element.attrib["id"])
        identifiers[path] = set(ids)
    referenced = set()
    for path, element in documents.items():
        for node in element.iter():
            if node.get("format") != "dita":
                continue
            parts = urlsplit(node.attrib["href"])
            target = Path(os.path.abspath(path.parent / parts.path))
            if target not in identifiers:
                raise ValueError(f"Missing generated topic: {target}")
            if any(part not in identifiers[target] for part in parts.fragment.split("/") if part):
                raise ValueError(f"Missing generated identifier: {node.attrib['href']}")
            if node.tag == "topicref":
                referenced.add(target)
    topics = {path for path in documents if path.suffix == ".dita"}
    if referenced != topics:
        raise ValueError("Maps do not reference exactly the generated topics")


def build(root: Path = ROOT, *, check=False) -> int:
    converter = Converter(root)
    outputs = converter.plan()
    reject_links(converter.output)
    # Validate all destinations before any write. Never clean unknown files.
    for path in outputs:
        reject_links(path)
        if path.exists() and not stat.S_ISREG(path.stat().st_mode):
            raise ValueError(f"Expected ordinary output: {path}")
    if converter.output.exists():
        for path in converter.output.rglob("*"):
            reject_links(path)
            if path.suffix in {".dita", ".ditamap"} and path not in outputs:
                raise ValueError(f"Unexpected generated file: {path}")
    if check:
        for path, data in outputs.items():
            if not path.exists() or safe_file(converter.root, path) != data:
                raise ValueError(f"DITA output missing or out of date: {path}")
        return len(converter.documents)
    for source, data in converter.inputs.items():
        if safe_file(converter.root, source) != data:
            raise ValueError(f"Source changed during reconstruction: {source}")
    for path, data in outputs.items():
        reject_links(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(prefix=".dita-", suffix=".tmp", dir=path.parent)
        try:
            with os.fdopen(descriptor, "wb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            reject_links(path)
            os.replace(temporary, path)
        finally:
            Path(temporary).unlink(missing_ok=True)
    return len(converter.documents)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Rebuild the bilingual DITA manual offline")
    parser.add_argument("--check", action="store_true", help="Compare without writing any file")
    args = parser.parse_args(argv)
    try:
        count = build(check=args.check)
    except (ValueError, OSError, UnicodeError, ET.ParseError) as error:
        print(f"DITA: {error}", file=sys.stderr)
        return 2
    print(f"DITA: {count} topics {'checked' if args.check else 'rebuilt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
