# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read the local DITA publication maps shared by all manual formats."""
from __future__ import annotations

import copy
import os
import stat
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit

if __package__:
    from ._local_output import reject_links
else:
    from _local_output import reject_links

LANGUAGES = ('fr', 'en')
ROOT = Path(__file__).resolve().parents[1]
XML_LANG = '{http://www.w3.org/XML/1998/namespace}lang'
DECLARATIONS = {
    kind: f'<!DOCTYPE {kind} PUBLIC "-//OASIS//DTD DITA 1.3 Base '
          f'{"Topic" if kind == "topic" else "Map"}//EN" '
          f'"{"basetopic" if kind == "topic" else "basemap"}.dtd">'
    for kind in ('topic', 'map')
}


@dataclass
class ManualTopic:
    path: str
    node: ET.Element
    group: str = ''


def safe_source(root: Path, relative: str | Path) -> bytes:
    root = Path(root).absolute()
    path = root / relative
    reject_links(path)
    if not path.resolve().is_relative_to(root.resolve()):
        raise ValueError(f'Source outside project: {relative}')
    if not stat.S_ISREG(path.stat().st_mode):
        raise ValueError(f'Ordinary source required: {relative}')
    return path.read_bytes()


def parse_xml(path: Path) -> ET.Element:
    reject_links(path)
    value = path.read_text(encoding='utf-8')
    if '<!ENTITY' in value.upper():
        raise ValueError('Custom XML entities are forbidden')
    for declaration in DECLARATIONS.values():
        value = value.replace(declaration, '')
    if '<!DOCTYPE' in value.upper():
        raise ValueError('Unexpected external XML declaration')
    return ET.fromstring(value)


def source_target(root: Path, source: str, href: str) -> str:
    parts = urlsplit(href)
    if parts.scheme or parts.netloc or parts.query or '\\' in parts.path:
        raise ValueError(f'Local DITA source expected: {href}')
    path = root / Path(source).parent / unquote(parts.path) if parts.path else root / source
    reject_links(path)
    path = Path(os.path.abspath(path))
    if not path.is_relative_to(root.absolute()):
        raise ValueError(f'Source outside project: {href}')
    return path.relative_to(root.absolute()).as_posix()


def collect_topics(root: Path, language: str) -> list[ManualTopic]:
    if language not in LANGUAGES:
        raise ValueError('Unsupported manual language')
    root = Path(root).absolute()
    mapping = f'docs/publication/manual-{language}.ditamap'
    safe_source(root, mapping)
    node = parse_xml(root / mapping)
    if node.tag != 'map' or node.get(XML_LANG, '').split('-')[0] != language:
        raise ValueError('Wrong publication map language or root')
    result = []
    seen = set()

    def visit(parent: ET.Element, group=''):
        for child in parent:
            if child.tag == 'title':
                continue
            if child.tag == 'topichead':
                visit(child, child.get('navtitle', group))
            elif child.tag == 'topicref' and child.get('format', 'dita') == 'dita':
                target = source_target(root, mapping, child.attrib['href'])
                if target in seen:
                    raise ValueError(f'Duplicate publication topic: {target}')
                seen.add(target)
                safe_source(root, target)
                topic = parse_xml(root / target)
                if topic.tag != 'topic' or topic.get(XML_LANG, '').split('-')[0] != language:
                    raise ValueError(f'Wrong topic root or language: {target}')
                ids = [item.get('id') for item in topic.iter() if item.get('id')]
                if len(ids) != len(set(ids)) or not topic.get('id'):
                    raise ValueError(f'Missing or repeated topic identifier: {target}')
                result.append(ManualTopic(target, topic, group))
                if len(child):
                    raise ValueError('Nested topicrefs are not supported by this publication map')
            else:
                raise ValueError(f'Unsupported map element: {child.tag}')
    visit(node)
    if not result:
        raise ValueError('Publication map has no topics')
    return result


def map_bytes(root: Path, language: str) -> bytes:
    """Compose the existing user and command maps without copying their text."""
    result = ET.Element('map', {'id': f'publication-{language}', XML_LANG: 'fr-CA' if language == 'fr' else 'en'})
    ET.SubElement(result, 'title').text = 'GNU Astrolist — Manuel utilisateur' if language == 'fr' else 'GNU Astrolist — User manual'
    ET.SubElement(result, 'topicref', {'href': f'{language}/NOTICE.dita', 'format': 'dita'})
    destination = root / 'docs/publication'
    for base in ('dita', 'man'):
        source = f'docs/{base}/manual-{language}.ditamap'
        safe_source(root, source)
        mapping = parse_xml(root / source)
        parent = result
        if base == 'man':
            parent = ET.SubElement(result, 'topichead', {'navtitle': 'Commandes' if language == 'fr' else 'Commands'})
        for child in mapping:
            if child.tag == 'title':
                continue
            item = copy.deepcopy(child)
            for reference in item.iter('topicref'):
                target = source_target(root, source, reference.attrib['href'])
                reference.set('href', os.path.relpath(root / target, destination).replace('\\', '/'))
            parent.append(item)
    # Keep the standard xml prefix, not a generated namespace alias.
    ET.register_namespace('xml', 'http://www.w3.org/XML/1998/namespace')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n' + DECLARATIONS['map'] + '\n').encode() + ET.tostring(result, encoding='utf-8') + b'\n'


def check_maps(root: Path) -> None:
    for language in LANGUAGES:
        path = f'docs/publication/manual-{language}.ditamap'
        if safe_source(root, path).replace(b'\r\n', b'\n') != map_bytes(root, language):
            raise ValueError(f'Publication map is out of date: {path}')
        collect_topics(root, language)


def build_maps(root: Path = ROOT, *, check=False) -> None:
    if check:
        check_maps(root)
        return
    for language in LANGUAGES:
        path = root / f'docs/publication/manual-{language}.ditamap'
        reject_links(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(map_bytes(root, language))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Assemble the two DITA publication maps')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    build_maps(check=args.check)
