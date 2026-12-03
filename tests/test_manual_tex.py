# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Offline structure, reproducibility, and input/output protection for manual export."""
from __future__ import annotations

import json
import os
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts import build_manual_tex as manual


def write(root: Path, name: str, data: str | bytes) -> None:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode() if isinstance(data, str) else data)


@pytest.fixture
def project(tmp_path):
    write(tmp_path, "pyproject.toml", '[project]\nversion = "0.11.0"\n')
    write(tmp_path, "scripts/build_manual_tex.py", "# synthetic generator input\n")
    for name in ("DejaVuSans.ttf", "DejaVuSans-Bold.ttf", "LICENSE_DEJAVU.txt"):
        write(tmp_path, manual.FONTS + name, "Synthetic font fixture, not used to compile.\n")
    svg = b'<svg xmlns="http://www.w3.org/2000/svg"><text>Synthetic</text></svg>\n'
    png = b"\x89PNG\r\n\x1a\nsynthetic bytes, not an observation"
    write(tmp_path, "docs/images/example.svg", svg)
    write(tmp_path, "docs/latex/assets/example.png", png)
    inventory = {"schema_version": 1, "images": [{
        "source": "docs/images/example.svg", "source_sha256": manual.digest(svg),
        "output": "docs/latex/assets/example.png", "output_sha256": manual.digest(png),
    }]}
    write(tmp_path, "docs/latex/assets/sources.json", json.dumps(inventory))
    write(tmp_path, "docs/OTHER.md", "Public synthetic reference\n")
    for language in ("fr", "en"):
        for folder, count in (("dita", 15), ("man", 2)):
            refs = []
            for index in range(count):
                name = f"{language}/{folder}-{index}.dita"
                refs.append(f'<topicref href="{name}"/>')
                root = ET.Element("topic", {"id": f"{folder}-{index}", "{http://www.w3.org/XML/1998/namespace}lang": language})
                ET.SubElement(root, "title").text = f"{language}: {folder} {index} α′°"
                metadata = ET.SubElement(ET.SubElement(root, "prolog"), "metadata")
                ET.SubElement(metadata, "othermeta", {"name": "man-date", "content": "2026-12-03"})
                ET.SubElement(metadata, "othermeta", {"name": "source-sha256", "content": "a" * 64})
                body = ET.SubElement(root, "body")
                p = ET.SubElement(body, "p")
                p.text = "Literal # $ % & _ { } ~ ^ \\ ≤ ± 62.72° α′″ "
                ET.SubElement(p, "ph", {"outputclass": "strong"}).text = "Bold"
                ET.SubElement(p, "ph", {"outputclass": "em"}).text = "Emphasis"
                ET.SubElement(p, "ph", {"outputclass": "code"}).text = "--min-altitude"
                ET.SubElement(p, "xref", {"href": "https://example.org/a?x=1&y=2#part"}).text = "Explicit external link"
                ET.SubElement(p, "xref", {"href": "#" + f"{folder}-{index}/s-example"}).text = "Internal section"
                ET.SubElement(p, "xref", {"href": "../../OTHER.md"}).text = "Public local source"
                ET.SubElement(body, "pre").text = '\\end{Verbatim}\n\\input{private} #$%&_{}~^\\\n--az-min 0 --max-altitude 80\n'
                section = ET.SubElement(body, "section", {"id": "s-example", "outputclass": "heading-level-2"})
                ET.SubElement(section, "title").text = "Observable result"
                ET.SubElement(section, "p").text = "Preserved paragraph."
                for tag in ("ol", "ul"):
                    listing = ET.SubElement(section, tag)
                    ET.SubElement(ET.SubElement(listing, "li"), "p").text = "One action per item."
                dl = ET.SubElement(section, "dl")
                entry = ET.SubElement(dl, "dlentry")
                ET.SubElement(entry, "dt").text = "--help [value]"
                ET.SubElement(ET.SubElement(entry, "dd"), "p").text = "Definition preserved."
                table = ET.SubElement(section, "simpletable")
                for tag, cells in (("sthead", ("Option", "Result")), ("strow", ("80°", "Inclusive limit"))):
                    row = ET.SubElement(table, tag)
                    for value in cells:
                        ET.SubElement(row, "stentry").text = value
                image = ET.SubElement(section, "image", {"href": "../../images/example.svg"})
                ET.SubElement(image, "alt").text = "Synthetic diagram with a full text explanation."
                write(tmp_path, f"docs/{folder}/{name}", ET.tostring(root, encoding="unicode"))
            write(tmp_path, f"docs/{folder}/manual-{language}.ditamap", '<map><title>Manual</title><topichead navtitle="Tasks">' + "".join(refs) + "</topichead></map>")
    return tmp_path


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_escaping_never_interprets_example_as_tex():
    assert manual.escape_tex('\\#$%&_{}~^') == r'\textbackslash{}\#\$\%\&\_\{\}\textasciitilde{}\textasciicircum{}'
    attack = '\\end{Verbatim}\n\\input{secrets}\n%&#_$~^{}'
    encoded = manual.code_tex(attack)
    assert '\\end{Verbatim}' not in encoded
    assert '\\input' not in encoded
    assert '\\char"005C{}' in encoded
    assert '\\char"007B{}' in encoded
    assert '\\char"0025{}' in encoded
    with pytest.raises(ValueError, match="contrôle"):
        manual.code_tex("hidden\x00data")


def test_prose_paths_wrap_but_actual_link_addresses_stay_unchanged(project):
    assert manual.prose_tex('docs/man/README.md') == r'docs/\allowbreak{}man/\allowbreak{}README.md'
    assert manual.prose_tex('Bayer/Flamsteed') == r'Bayer/\allowbreak{}Flamsteed'
    sources = manual.Sources(project)
    topics = manual.load_topics(sources, 'fr')
    renderer = manual.Renderer(sources, topics, [], 'fr')
    link = ET.fromstring('<xref href="https://example.org/docs/page">docs/page</xref>')
    assert renderer.render(link, topics[0].path) == r'\href{https://example.org/docs/page}{docs/\allowbreak{}page}'
    outputs = manual.build(manual.Sources(project))
    for language in ('fr', 'en'):
        assert b'\\begin{document}\n\\raggedright\n' in outputs[f'docs/latex/manuel-{language}.tex']


def test_complete_bilingual_books_use_maps_tables_lists_images_links_and_metadata(project):
    source = project / 'docs/dita/fr/dita-0.dita'
    topic = ET.fromstring(source.read_bytes())
    topic.find('.//dd').text = '\n    '
    topic.find('.//section/p').text = 'Preserved paragraph.   '
    topic.find('.//pre').text += 'trailing  \n'
    source.write_bytes(ET.tostring(topic))
    outputs = manual.build(manual.Sources(project))
    manifest = json.loads(outputs[manual.OUTPUTS[2]])
    for language in ("fr", "en"):
        text = outputs[f"docs/latex/manuel-{language}.tex"].decode()
        assert all(line == line.rstrip(' \t') for line in text.splitlines())
        if language == 'fr':
            assert manual.code_tex('trailing  ') in text
        chapters = manifest["manuals"][language]["chapters"]
        assert len(chapters) == 17
        assert text.count('\\chapter{') == len(chapters)
        for chapter in chapters:
            assert manual.escape_tex(chapter['title']) in text
            assert manual.anchor(chapter['source'], '') in text
        for token in (r'\begin{longtable}', r'\begin{enumerate}', r'\begin{itemize}',
                      r'\begin{description}', r'\includegraphics', r'\hyperlink',
                      'https://example.org/', manual.REPOSITORY + 'docs/OTHER.md',
                      'Synthetic diagram with a full text explanation.', 'Preserved paragraph.',
                      '2026', 'Version 0.11.0', 'α′°', '≤ ± 62.72° α′″'):
            assert token in text
        assert 'man-date' not in text
        assert 'source-sha256' not in text
        assert {'name': 'source-sha256', 'content': 'a' * 64} in chapters[0]['metadata']
        assert {'name': 'man-date', 'content': '2026-12-03'} in chapters[0]['metadata']
        assert r'\input{private}' not in text
        assert manifest['output_sha256'][f'docs/latex/manuel-{language}.tex'] == manual.digest(outputs[f'docs/latex/manuel-{language}.tex'])
        assert manifest['manuals'][language]['edition'] == '2026-12-03'
        assert manifest['manuals'][language]['images'] == ['docs/images/example.svg']
    assert str(project) not in str(outputs)
    assert manual.build(manual.Sources(project)) == outputs


def test_number_of_chapters_is_dynamic_not_hardcoded(project):
    path = project / 'docs/dita/manual-fr.ditamap'
    root = ET.fromstring(path.read_bytes())
    head = root.find('topichead')
    head.remove(head[-1])
    path.write_bytes(ET.tostring(root))
    outputs = manual.build(manual.Sources(project))
    data = json.loads(outputs[manual.OUTPUTS[2]])
    assert len(data['manuals']['fr']['chapters']) == 16
    assert len(data['manuals']['en']['chapters']) == 17


def test_toc_reserves_number_columns_without_reducing_body_font(project):
    outputs = manual.build(manual.Sources(project))
    for language in ('fr', 'en'):
        text = outputs[f'docs/latex/manuel-{language}.tex'].decode()
        assert r'\documentclass[12pt,a4paper]{report}' in text
        assert r'\renewcommand{\@pnumwidth}{3em}' in text
        assert r'\renewcommand{\@tocrmarg}{4em}' in text
        chapter_style = text.split(r'\renewcommand*\l@chapter[2]{', 1)[1].split(r'\renewcommand*\l@section', 1)[0]
        assert r'\setlength\@tempdima{2.8em}' in chapter_style
        assert r'\leavevmode \bfseries' in chapter_style
        assert r'\advance\leftskip\@tempdima' in chapter_style
        assert r'\renewcommand*\l@section{\@dottedtocline{1}{1.5em}{3.8em}}' in text


def test_nested_numbered_lists_keep_their_own_start_counter(project):
    sources = manual.Sources(project)
    topics = manual.load_topics(sources, 'fr')
    renderer = manual.Renderer(sources, topics, [], 'fr')
    element = ET.fromstring('<ol outputclass="start-2"><li>Outer<ol outputclass="start-3"><li>Inner</li></ol></li></ol>')
    rendered = renderer.render(element, topics[0].path)
    assert r'\setcounter{enumi}{1}' in rendered
    assert r'\setcounter{enumii}{2}' in rendered
    assert renderer.ordered_depth == 0


def test_crlf_inputs_keep_identical_tex_and_manifest(project):
    expected = manual.build(manual.Sources(project))
    for path in project.rglob('*'):
        if path.suffix in {'.py', '.toml', '.dita', '.ditamap', '.json', '.svg', '.txt'}:
            data = path.read_bytes()
            path.write_bytes(data.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n'))
    assert manual.build(manual.Sources(project)) == expected


def test_check_reads_only_and_detects_drift(project, monkeypatch):
    manual.export(project)
    before = snapshot(project)

    def forbidden(*args, **kwargs):
        raise AssertionError('Read-only check attempted a write')

    monkeypatch.setattr(manual.tempfile, 'mkstemp', forbidden)
    monkeypatch.setattr(manual.os, 'replace', forbidden)
    monkeypatch.setattr(Path, 'mkdir', forbidden)
    manual.export(project, check=True)
    assert snapshot(project) == before
    target = project / manual.OUTPUTS[0]
    target.write_bytes(b'Edited stale output')
    with pytest.raises(ValueError, match='périmé'):
        manual.export(project, check=True)
    assert target.read_bytes() == b'Edited stale output'


@pytest.mark.parametrize('name', ['docs/images/example.svg', 'docs/latex/assets/example.png'])
def test_old_png_or_old_svg_is_rejected_without_writes(project, name):
    manual.export(project)
    target = project / name
    target.write_bytes(target.read_bytes() + b'changed')
    before = snapshot(project)
    with pytest.raises(ValueError, match="image périmée"):
        manual.export(project)
    assert snapshot(project) == before


def test_source_change_requires_regeneration(project):
    manual.export(project)
    target = project / 'docs/dita/fr/dita-0.dita'
    target.write_text(target.read_text().replace('Preserved paragraph.', 'Changed source.'), encoding='utf-8')
    before = snapshot(project)
    with pytest.raises(ValueError, match='périmé'):
        manual.export(project, check=True)
    assert snapshot(project) == before
    manual.export(project)
    assert b'Changed source.' in (project / manual.OUTPUTS[0]).read_bytes()


@pytest.mark.parametrize('target', ['docs/dita/fr/dita-0.dita', 'docs/latex/manuel-fr.tex'])
def test_hard_linked_inputs_or_outputs_are_refused(project, target):
    path = project / target
    if not path.exists():
        path.write_bytes(b'Existing source must stay intact')
    twin = project / 'linked-source'
    os.link(path, twin)
    before = path.read_bytes()
    with pytest.raises(ValueError, match='liens physiques'):
        manual.export(project)
    assert twin.read_bytes() == before
    assert path.read_bytes() == before


def test_parent_junction_metadata_is_rejected(project, monkeypatch):
    original = Path.lstat

    def fake(path, *args, **kwargs):
        info = original(path, *args, **kwargs)
        if path == project / 'docs/dita':
            class Reparse:
                st_mode = info.st_mode
                st_file_attributes = 0x400
            return Reparse()
        return info

    monkeypatch.setattr(Path, 'lstat', fake)
    with pytest.raises(ValueError, match='jonction'):
        manual.export(project)


@pytest.mark.parametrize('href', ['../../../../outside.dita', 'E:/MyWorks/private.dita', '//server/share.dita'])
def test_map_cannot_read_outside_or_usb_paths(project, href):
    path = project / 'docs/dita/manual-fr.ditamap'
    path.write_text(f'<map><topicref href="{href}"/></map>', encoding='utf-8')
    with pytest.raises(ValueError):
        manual.export(project)
    assert not (project / manual.OUTPUTS[0]).exists()


@pytest.mark.parametrize('replacement', ['<unknown>Must not disappear</unknown>', '<xref href="#missing">Broken anchor</xref>'])
def test_unknown_markup_and_broken_internal_link_are_refused(project, replacement):
    path = project / 'docs/dita/fr/dita-0.dita'
    path.write_text(path.read_text().replace('Preserved paragraph.', replacement), encoding='utf-8')
    with pytest.raises(ValueError):
        manual.export(project)


def test_entity_declarations_are_refused(project):
    path = project / 'docs/dita/manual-fr.ditamap'
    path.write_text('<!DOCTYPE map [<!ENTITY secret SYSTEM "file:///private">]><map>&secret;</map>', encoding='utf-8')
    with pytest.raises(ValueError, match='entité'):
        manual.export(project)


def test_cli_has_fixed_outputs_and_reports_errors(project, monkeypatch, capsys):
    monkeypatch.setattr(manual, 'ROOT', project)
    assert manual.main([]) == 0
    assert manual.main(['--check']) == 0
    with pytest.raises(SystemExit) as error:
        manual.main(['--output', 'E:/MyWorks/manual.tex'])
    assert error.value.code == 2
    (project / manual.OUTPUTS[0]).unlink()
    assert manual.main(['--check']) == 2
    assert 'Export LaTeX refusé' in capsys.readouterr().err


def test_interrupted_publication_cleans_temporaries_and_is_recoverable(project, monkeypatch):
    original = manual.os.replace
    count = 0

    def interrupted(source, target):
        nonlocal count
        count += 1
        if count == 2:
            raise OSError('Synthetic disk error')
        return original(source, target)

    monkeypatch.setattr(manual.os, 'replace', interrupted)
    with pytest.raises(OSError, match='Synthetic disk error'):
        manual.export(project)
    assert not list((project / 'docs/latex').glob('.manual-*.tmp'))
    monkeypatch.setattr(manual.os, 'replace', original)
    manual.export(project)
    manual.export(project, check=True)


def test_canonical_maps_export_every_topic_in_both_languages():
    sources = manual.Sources(manual.ROOT)
    result = manual.build(sources)
    for language in ('fr', 'en'):
        expected = []
        for folder in ('dita', 'man'):
            path = manual.ROOT / f'docs/{folder}/manual-{language}.ditamap'
            expected.extend(ET.parse(path).getroot().iter('topicref'))
        assert result[f'docs/latex/manuel-{language}.tex'].count(b'\\chapter{') == len(expected)
