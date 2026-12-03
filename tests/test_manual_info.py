# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Deterministic offline checks of DITA-to-Texinfo content and navigation."""
from __future__ import annotations

import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts import build_manual_info as info


def write(root: Path, name: str, content: str) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8', newline='\n')


@pytest.fixture
def project(tmp_path):
    write(tmp_path, 'pyproject.toml', '[project]\nversion = "0.11.0"\n')
    write(tmp_path, 'docs/images/diagram.svg', '<svg xmlns="http://www.w3.org/2000/svg"/>')
    write(tmp_path, 'docs/OTHER.md', '# Public reference\n')
    for lang in ('fr', 'en'):
        other = 'en' if lang == 'fr' else 'fr'
        mapping = ET.Element('map', {'id': 'publication-' + lang, info_lang(): lang})
        group = ET.SubElement(mapping, 'topichead', {'navtitle': 'Synthetic reader path'})
        for index in range(2):
            topic = ET.Element('topic', {'id': 'topic-' + str(index), info_lang(): lang})
            ET.SubElement(topic, 'title').text = 'Title: chapter ' + str(index) + ' α′°'
            body = ET.SubElement(topic, 'body')
            p = ET.SubElement(body, 'p')
            p.text = 'An introduction with @ {braces}, exact values ≤ 80° and α′″. '
            ET.SubElement(p, 'ph', {'outputclass': 'strong'}).text = 'Strong words'
            ET.SubElement(p, 'ph', {'outputclass': 'em'}).text = 'Emphasis'
            ET.SubElement(p, 'ph', {'outputclass': 'code'}).text = '--max-altitude 80'
            ET.SubElement(p, 'ph', {'outputclass': 'command'}).text = 'gnu-astrolist'
            ET.SubElement(p, 'xref', {'href': '../' + other + '/topic-0.dita#topic-0'}).text = 'Other language'
            ET.SubElement(p, 'xref', {'href': 'topic-1.dita#topic-1/section-main'}).text = 'Internal reference, with comma'
            ET.SubElement(p, 'xref', {'href': 'https://example.org/a,b?x=1&y=2'}).text = 'External, explicit link'
            ET.SubElement(p, 'xref', {'href': '../../OTHER.md'}).text = 'Public local document'
            ET.SubElement(body, 'pre').text = '@end example\n@node Evil\n@bye\n@{literal}\ncommand --option {value}  \n'
            section = ET.SubElement(body, 'section', {'id': 'section-main', 'outputclass': 'heading-level-2'})
            ET.SubElement(section, 'title').text = 'Main section'
            ET.SubElement(section, 'p').text = 'A preserved paragraph.'
            image = ET.SubElement(section, 'image', {'href': '../../images/diagram.svg'})
            ET.SubElement(image, 'alt').text = 'Synthetic diagram: full description without relying on an image.'
            ET.SubElement(section, 'p').text = 'The paragraph after the diagram remains available.'
            for tag in ('ol', 'ul'):
                listing = ET.SubElement(section, tag, {'outputclass': 'start-3'} if tag == 'ol' else {})
                ET.SubElement(ET.SubElement(listing, 'li'), 'p').text = 'First action'
                ET.SubElement(ET.SubElement(listing, 'li'), 'p').text = 'Second action'
            dl = ET.SubElement(section, 'dl')
            entry = ET.SubElement(dl, 'dlentry')
            ET.SubElement(entry, 'dt').text = '--help {value}'
            ET.SubElement(ET.SubElement(entry, 'dd'), 'p').text = 'Definition of the option.'
            table = ET.SubElement(section, 'simpletable')
            for tag, values in (('sthead', ('Option', 'Result')), ('strow', ('80°', 'Inclusive boundary'))):
                row = ET.SubElement(table, tag)
                for value in values:
                    ET.SubElement(row, 'stentry').text = value
            for level in (3, 4):
                sub = ET.SubElement(body, 'section', {'id': 'section-' + str(level), 'outputclass': f'heading-level-{level}'})
                ET.SubElement(sub, 'title').text = 'Nested section ' + str(level)
                ET.SubElement(sub, 'p', {'id': 'paragraph-' + str(level)}).text = 'Nested content ' + str(level)
            write(tmp_path, f'docs/dita/{lang}/topic-{index}.dita', ET.tostring(topic, encoding='unicode'))
            ET.SubElement(group, 'topicref', {'href': f'../dita/{lang}/topic-{index}.dita', 'format': 'dita'})
        write(tmp_path, f'docs/publication/manual-{lang}.ditamap', ET.tostring(mapping, encoding='unicode'))
    return tmp_path


def info_lang():
    return '{http://www.w3.org/XML/1998/namespace}lang'


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob('*') if p.is_file()}


def test_complete_bilingual_navigation_content_and_determinism(project):
    before = snapshot(project)
    for language in ('fr', 'en'):
        rendered = info.render_manual(project, language)
        assert rendered == info.render_manual(project, language)
        assert '@node Top\n@top GNU Astrolist' in rendered
        assert '@documentencoding UTF-8' in rendered
        assert f'@setfilename gnu-astrolist-{language}.info' in rendered
        assert rendered.count('@chapter ') == 2
        assert rendered.count('@section ') == 2
        assert rendered.count('@subsection ') == 2
        assert rendered.count('@subsubsection ') == 2
        nodes = re.findall(r'^@node (.+)$', rendered, re.M)
        assert len(nodes) == len(set(nodes))
        assert all(name.isascii() for name in nodes)
        assert rendered.count('@menu\n') == 7  # Top plus chapter/section parents.
        for name in nodes[1:]:
            assert ': ' + name + '.' in rendered
        for token in ('@strong{Strong words}', '@emph{Emphasis}', '@code{--max-altitude 80}',
                      '@enumerate 3', '@itemize @bullet', '@table @asis', '@item --help @{value@}',
                      '@multitable @columnfractions 0.5 0.5', '@headitem Option @tab Result',
                      '@item 80° @tab Inclusive boundary', 'First action', 'Second action',
                      'Synthetic diagram: full description', 'The paragraph after the diagram remains available.',
                      'Nested content 4', 'α′″', '≤ 80°', 'Version 0.11.0', 'Synthetic reader path'):
            assert token in rendered
        internal = info.node_name(f'docs/dita/{language}/topic-1.dita', 'section-main')
        assert '@ref{' + internal + ',,Internal reference@comma{} with comma}' in rendered
        assert '@uref{https://example.org/a@comma{}b?x=1&y=2,External@comma{} explicit link}' in rendered
        other = 'en' if language == 'fr' else 'fr'
        assert info.REPOSITORY + f'docs/dita/{other}/topic-0.dita#topic-0' in rendered
        assert info.REPOSITORY + 'docs/OTHER.md' in rendered
        assert info.REPOSITORY + 'docs/images/diagram.svg' in rendered
        assert '@anchor{' + info.node_name(f'docs/dita/{language}/topic-0.dita', 'paragraph-4') + '}' in rendered
        assert str(project) not in rendered
        assert '\\input' not in rendered
    assert snapshot(project) == before


def test_code_escaping_preserves_literal_commands_and_prevents_injection(project):
    assert info.escape('@{}') == '@@@{@}'
    rendered = info.render_manual(project, 'fr')
    assert '@@end example\n@@node Evil\n@@bye\n@@@{literal@}\ncommand --option @{value@}  \n@end example' in rendered
    assert '@node Evil' not in rendered.split('@@node Evil')[0]
    assert not re.search(r'^@node Evil$', rendered, re.M)
    assert rendered.count('\n@bye\n') == 1
    assert '\n@end example\n' in rendered
    with pytest.raises(ValueError, match='contrôle'):
        info.escape('bad\x00text')


def test_corrected_dita_topic_propagates_without_markdown_rebuild(project):
    old = info.render_manual(project, 'fr')
    path = project / 'docs/dita/fr/topic-0.dita'
    topic = ET.fromstring(path.read_bytes())
    topic.find('.//section/p').text = 'A correction made directly to the canonical DITA topic.'
    path.write_bytes(ET.tostring(topic))
    new = info.render_manual(project, 'fr')
    assert old != new
    assert 'A correction made directly to the canonical DITA topic.' in new
    assert re.findall(r'^@node (.+)$', old, re.M) == re.findall(r'^@node (.+)$', new, re.M)


def test_skipped_heading_levels_keep_siblings_at_the_same_navigation_depth(project):
    path = project / 'docs/dita/fr/topic-0.dita'
    topic = ET.fromstring(path.read_bytes())
    body = topic.find('body')
    body.remove(body.find("section[@id='section-3']"))
    sibling = ET.SubElement(body, 'section', {'id': 'sibling-four', 'outputclass': 'heading-level-4'})
    ET.SubElement(sibling, 'title').text = 'Sibling at the same source level'
    path.write_bytes(ET.tostring(topic))
    topics = info.collect_topics(project, 'fr')
    renderer = info.Renderer(project, topics, 'fr')
    first = renderer.headings['docs/dita/fr/topic-0.dita', 'section-4']
    second = renderer.headings['docs/dita/fr/topic-0.dita', 'sibling-four']
    assert first.level == second.level == 2
    parent = renderer.headings['docs/dita/fr/topic-0.dita', 'section-main']
    assert parent.children == [first, second]


@pytest.mark.parametrize('replacement', [
    '<unknown>Must never vanish silently</unknown>',
    '<xref href="#missing">Missing anchor</xref>',
    '<xref href="topic-1.dita#wrong-topic/section-main">Wrong topic</xref>',
    '<xref href="file:///E:/MyWorks/private">External file</xref>',
    '<xref href="../../../../private">Escaping path</xref>',
    '<image href="../../images/diagram.svg"/>',
    '<ol outputclass="start-0"><li>Invalid start</li></ol>',
    '<simpletable><strow><stentry>A</stentry></strow><strow/></simpletable>',
])
def test_unsupported_or_invalid_content_is_rejected(project, replacement):
    path = project / 'docs/dita/fr/topic-0.dita'
    text = path.read_text(encoding='utf-8')
    path.write_text(text.replace('A preserved paragraph.', replacement), encoding='utf-8')
    before = snapshot(project)
    with pytest.raises((ValueError, FileNotFoundError)):
        info.render_manual(project, 'fr')
    assert snapshot(project) == before


def test_linked_sources_and_outputs_are_rejected(project, monkeypatch):
    source = project / 'docs/dita/fr/topic-0.dita'
    os.link(source, project / 'source-twin')
    with pytest.raises(ValueError, match='liens physiques'):
        info.render_manual(project, 'fr')
    (project / 'source-twin').unlink()
    output = project / 'local/manual.texi'
    output.parent.mkdir()
    output.write_text('Source copy must survive', encoding='utf-8')
    os.link(output, project / 'output-twin')
    monkeypatch.setattr(info, 'ROOT', project)
    assert info.main(['--language', 'fr', '--output', str(output), '--overwrite']) == 2
    assert output.read_text(encoding='utf-8') == 'Source copy must survive'


def test_cli_outputs_only_to_local_texi_with_explicit_replacement(project, monkeypatch, capsys):
    monkeypatch.setattr(info, 'ROOT', project)
    output = project / 'local/manual.texi'
    output.parent.mkdir()
    assert info.main(['--language', 'fr', '--output', str(output)]) == 0
    assert output.read_text(encoding='utf-8') == info.render_manual(project, 'fr')
    output.write_text('Previous output', encoding='utf-8')
    assert info.main(['--language', 'fr', '--output', str(output)]) == 2
    assert output.read_text(encoding='utf-8') == 'Previous output'
    assert info.main(['--language', 'fr', '--output', str(output), '--overwrite']) == 0
    assert info.main(['--language', 'en']) == 0
    assert '@documentlanguage en' in capsys.readouterr().out
    before = snapshot(project)
    assert info.main(['--language', 'fr', '--output', str(project / 'docs/manual.texi')]) == 2
    assert info.main(['--language', 'fr', '--output', str(project / 'local/manual.pdf')]) == 2
    assert info.main(['--language', 'fr', '--overwrite']) == 2
    assert snapshot(project) == before


def test_shared_source_reader_rejects_entities_before_rendering(project):
    path = project / 'docs/dita/fr/topic-0.dita'
    original = path.read_text(encoding='utf-8')
    path.write_text('<!DOCTYPE topic [<!ENTITY hidden SYSTEM "file:///private">]>' + original, encoding='utf-8')
    with pytest.raises(ValueError, match='entities'):
        info.render_manual(project, 'fr')


def test_language_and_missing_title_are_rejected(project):
    with pytest.raises(ValueError, match='Langue'):
        info.render_manual(project, 'other')
    path = project / 'docs/dita/fr/topic-0.dita'
    topic = ET.fromstring(path.read_bytes())
    topic.remove(topic.find('title'))
    path.write_bytes(ET.tostring(topic))
    with pytest.raises(ValueError, match='incomplète'):
        info.render_manual(project, 'fr')
