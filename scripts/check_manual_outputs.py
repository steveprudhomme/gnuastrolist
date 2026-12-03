# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check generated manual artifacts locally; visual and reader trials stay separate."""
from __future__ import annotations

import argparse
import json
import re
import unicodedata
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

from pypdf import PdfReader

if __package__:
    from .manual_sources import collect_topics, safe_source, source_target
else:
    from manual_sources import collect_topics, safe_source, source_target


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.ids = set()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        for name in ('src', 'href'):
            if attrs.get(name):
                self.targets.append(attrs[name])


def check_html(folder: Path) -> dict:
    documents = {}
    for path in folder.rglob('*.html'):
        parser = Links()
        parser.feed(path.read_text(encoding='utf-8'))
        documents[path.resolve()] = parser
    if (folder / 'index.html').resolve() not in documents:
        raise ValueError('Missing HTML entry page')
    local_links = external = 0
    for path, parser in documents.items():
        for href in parser.targets:
            parts = urlsplit(href)
            if parts.scheme or parts.netloc:
                external += 1
                continue
            target = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if not target.is_relative_to(folder.resolve()) or not target.is_file():
                raise ValueError(f'Missing or escaping HTML resource: {path.name}: {href}')
            if parts.fragment and target in documents and unquote(parts.fragment) not in documents[target].ids:
                raise ValueError(f'Missing HTML anchor: {path.name}: {href}')
            local_links += 1
    return {'documents': len(documents), 'local_links_and_resources': local_links,
            'external_links_not_followed': external}


def check(folder: Path, language: str) -> dict:
    base = folder / language
    pdf = PdfReader(base / 'pdf' / f'manual-{language}.pdf')
    text = '\n'.join(page.extract_text() or '' for page in pdf.pages)
    if not pdf.pages or not pdf.outline or '\ufffd' in text:
        raise ValueError('PDF pages, bookmarks or character check failed')
    internal = 0
    sample = None
    names = pdf.named_destinations
    for page_index, page in enumerate(pdf.pages):
        for reference in page.get('/Annots', []):
            link = reference.get_object()
            action = link.get('/A', {})
            if link.get('/Dest') is not None or action.get('/S') == '/GoTo':
                destination = link.get('/Dest', action.get('/D'))
                if isinstance(destination, str):
                    if destination not in names:
                        raise ValueError('Unresolved named PDF destination')
                    target_page = pdf.get_destination_page_number(names[destination])
                elif isinstance(destination, list) and destination:
                    reference = destination[0]
                    target_page = next((i for i, item in enumerate(pdf.pages)
                                        if item.indirect_reference == reference), None)
                else:
                    raise ValueError('Unsupported internal PDF destination')
                if target_page is None or target_page < 0:
                    raise ValueError('Unresolved PDF link page')
                sample = sample or {'source_page': page_index + 1, 'target_page': target_page + 1}
                internal += 1
    if not internal or 'GNU Astrolist' not in text:
        raise ValueError('PDF internal links or manual title missing')
    def plain(value):
        return ''.join(char for char in unicodedata.normalize('NFKC', value).casefold() if char.isalnum())
    pdf_text = plain(text)
    snapshot = folder / '.work/inputs'
    illustrations = set()
    if snapshot.is_dir():
        for topic in collect_topics(snapshot, language):
            for image in topic.node.iter('image'):
                path = source_target(snapshot, topic.path, image.attrib['href'])
                if path in illustrations or not path.endswith('.svg'):
                    continue
                source = ET.fromstring(safe_source(snapshot, path))
                label = next(source.iter('{http://www.w3.org/2000/svg}text'), None)
                if label is not None and plain(''.join(label.itertext())) not in pdf_text:
                    raise ValueError(f'Illustration heading missing from PDF: {path}')
                illustrations.add(path)
    info = (base / 'info' / f'gnu-astrolist-{language}.info').read_text(encoding='utf-8')
    nodes = set(re.findall(r'^File: [^\n]*?Node: ([^,\n]+)', info, re.MULTILINE))
    if 'Top' not in nodes or '* Menu:' not in info:
        raise ValueError('Info Top or menus missing')
    references = re.findall(r'\*note\s+[^:]+:\s*(n-[a-f0-9]+)', info, re.IGNORECASE)
    if not references or any(target not in nodes for target in references):
        raise ValueError('Info cross-reference missing')
    for command in ('gnu-astrolist', 'gnu-astrolist-cache'):
        roff = (base / 'man/man1' / f'{command}.1').read_text(encoding='utf-8')
        if '.TH ' not in roff or '.SH ' not in roff:
            raise ValueError('Missing man page structure')
    return {'pdf': {'pages': len(pdf.pages), 'top_level_bookmarks': len(pdf.outline),
                    'internal_links': internal, 'sample_resolved_link': sample, 'replacement_characters': 0,
                    'svg_illustration_headings_checked': len(illustrations)},
            'html5': check_html(base / 'html5'),
            'info': {'nodes': len(nodes), 'internal_references': len(references)},
            'man': {'pages': 2}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--language', choices=('fr', 'en'), action='append')
    args = parser.parse_args()
    print(json.dumps({language: check(args.output, language)
                      for language in (args.language or ('fr', 'en'))}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
