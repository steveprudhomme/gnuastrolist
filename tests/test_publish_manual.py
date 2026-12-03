# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Publication contracts exercised with offline executable tool doubles."""

from __future__ import annotations

import importlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]

# This executable double records actual input content instead of mocking the
# publisher's internal functions. It needs neither Java nor installed converters.
FAKE_TOOL = r'''
import html
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

role, mode, log = sys.argv[1:4]
args = sys.argv[4:]

def option(name):
    for index, value in enumerate(args):
        if value.startswith(name + '='):
            return value.split('=', 1)[1]
        if value == name:
            return args[index + 1]
    raise SystemExit('Missing option: ' + name)

def dita_text(path, visited=None):
    visited = set() if visited is None else visited
    path = path.resolve()
    if path in visited:
        return ''
    visited.add(path)
    node = ET.parse(path).getroot()
    text = ' '.join(node.itertext())
    for ref in node.iter('topicref'):
        href = ref.get('href', '').split('#')[0]
        if href and '://' not in href:
            text += '\n' + dita_text(path.parent / href, visited)
    return text

def minimal_pdf():
    chunks = [b'%PDF-1.4\n']
    objects = [b'<< /Type /Catalog /Pages 2 0 R >>',
               b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
               b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] >>']
    offsets = []
    for index, obj in enumerate(objects, 1):
        offsets.append(sum(map(len, chunks)))
        chunks.append(str(index).encode() + b' 0 obj\n' + obj + b'\nendobj\n')
    xref = sum(map(len, chunks))
    chunks.append(b'xref\n0 4\n0000000000 65535 f \n')
    for offset in offsets:
        chunks.append(('%010d 00000 n \n' % offset).encode())
    chunks.append(b'trailer\n<< /Size 4 /Root 1 0 R >>\nstartxref\n'
                  + str(xref).encode() + b'\n%%EOF\n')
    return b''.join(chunks)

if role == 'dita':
    source = Path(option('--input'))
    kind = option('--format')
    target = Path(option('--output'))
    text = dita_text(source)
else:
    source = Path(args[-1])
    kind = 'info'
    target = Path(option('--output'))
    text = source.read_text(encoding='utf-8')

with Path(log).open('a', encoding='utf-8') as stream:
    stream.write(json.dumps({'role': role, 'kind': kind, 'args': args,
                             'input': str(source), 'text': text}) + '\n')
if mode == 'fail_' + kind:
    raise SystemExit(7)
if mode == 'empty_' + kind:
    raise SystemExit(0)
if role == 'dita':
    target.mkdir(parents=True, exist_ok=True)
    if kind == 'pdf':
        base = next(value.split('=', 1)[1] for value in args
                    if value.startswith('-Dargs.output.base='))
        (target / (base + '.pdf')).write_bytes(minimal_pdf())
    else:
        (target / 'index.html').write_text(
            '<!doctype html><html><head><meta charset="utf-8"><title>Fixture</title>'
            '</head><body><h1>Fixture</h1><p>' + html.escape(text)
            + '</p></body></html>', encoding='utf-8')
else:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text('This is ' + target.name
                      + ', produced by a test double.\n\x1f\nFile: '
                      + target.name + ',  Node: Top,  Up: (dir)\n\n'
                      + text + '\n', encoding='utf-8')
'''


@pytest.fixture(scope="session")
def publication_template(tmp_path_factory):
    destination = tmp_path_factory.mktemp("publication-template")
    for name in ("docs", "scripts", "src", "requirements", "tests", "changes", ".github"):
        shutil.copytree(ROOT / name, destination / name,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.egg-info"))
    for path in ROOT.iterdir():
        if path.is_file() and (path.suffix in {".md", ".toml"} or path.name == "LICENSE"):
            shutil.copy2(path, destination / path.name)
    return destination


@pytest.fixture
def project(tmp_path, publication_template):
    destination = tmp_path / "project"
    shutil.copytree(publication_template, destination)
    return destination


@pytest.fixture
def publisher():
    return importlib.import_module("scripts.publish_manual")


def tools(project, mode="ok"):
    directory = project / "local" / "fake-tools"
    directory.mkdir(parents=True, exist_ok=True)
    executable = directory / "converter.py"
    executable.write_text(FAKE_TOOL, encoding="utf-8")
    log = directory / "calls.jsonl"
    return {
        "dita": [sys.executable, str(executable), "dita", mode, str(log)],
        "texi2any": [sys.executable, str(executable), "texi2any", mode, str(log)],
    }, log


def snapshot(directory):
    return {p.relative_to(directory): p.read_bytes()
            for p in directory.rglob("*") if p.is_file()}


def calls(log):
    return [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]


def test_check_sources_is_read_only_and_needs_no_external_tools(project, publisher):
    before = snapshot(project)
    result = publisher.check_sources(project)
    assert isinstance(result, dict)
    assert snapshot(project) == before


@pytest.mark.parametrize("languages", [("fr",), ("en",), ("fr", "en")])
def test_complete_publication_runs_tools_and_preserves_sources(project, publisher, languages):
    configured, log = tools(project)
    before = snapshot(project / "docs")
    output = project / "local" / "manual-publication"
    result = publisher.publish(project, output, languages=languages, tools=configured)
    assert isinstance(result, dict)
    assert snapshot(project / "docs") == before
    invoked = calls(log)
    assert [call["kind"] for call in invoked].count("pdf") == len(languages)
    assert [call["kind"] for call in invoked].count("html5") == len(languages)
    assert [call["kind"] for call in invoked].count("info") == len(languages)
    assert len(list(output.rglob("*.pdf"))) == len(languages)
    assert len(list(output.rglob("*.info"))) == len(languages)
    assert len(list(output.rglob("*.1"))) == 2 * len(languages)
    assert len(list(output.rglob("*.texi"))) == len(languages)
    assert len(list(output.rglob("index.html"))) == len(languages)
    for call in invoked:
        assert Path(call["input"]).is_absolute()
        if call["role"] == "dita":
            assert any(arg.startswith("--temp=") for arg in call["args"])
            if call["kind"] == "pdf":
                assert "-Dpdf.formatter=fop" in call["args"]
        else:
            assert "--info" in call["args"]
            assert "--no-split" in call["args"]


@pytest.mark.parametrize("mode", ["fail_pdf", "fail_html5", "fail_info",
                                 "empty_pdf", "empty_html5", "empty_info"])
def test_failed_or_incomplete_generator_is_not_reported_success(project, publisher, mode):
    configured, log = tools(project, mode)
    before = snapshot(project / "docs")
    output = project / "local" / "failed-publication"
    with pytest.raises((RuntimeError, subprocess.SubprocessError)) as refused:
        publisher.publish(project, output, languages=("fr",), tools=configured)
    assert log.exists()
    assert any(mode.endswith(call["kind"]) for call in calls(log))
    assert refused.value.report["complete"] is False
    assert json.loads((output / "publication.json").read_text(encoding="utf-8"))["complete"] is False
    assert snapshot(project / "docs") == before


@pytest.mark.parametrize("destination", ["docs/man", "src", "local", "outside"])
def test_invalid_destinations_are_refused_before_tools_run(project, publisher, destination):
    configured, log = tools(project)
    output = project.parent / "outside" if destination == "outside" else project / destination
    before = snapshot(project / "docs")
    with pytest.raises((ValueError, OSError)):
        publisher.publish(project, output, tools=configured)
    assert not log.exists()
    assert snapshot(project / "docs") == before
    if destination == "outside":
        assert not output.exists()


def test_preexisting_output_is_never_overwritten(project, publisher):
    configured, log = tools(project)
    output = project / "local" / "existing"
    output.mkdir()
    sentinel = output / "personal.txt"
    sentinel.write_text("preserve this file", encoding="utf-8")
    before = snapshot(output)
    with pytest.raises((ValueError, OSError)):
        publisher.publish(project, output, tools=configured)
    assert snapshot(output) == before
    assert not log.exists()


def test_linked_output_parent_cannot_write_to_an_external_archive(project, publisher):
    configured, log = tools(project)
    archive = project.parent / "synthetic-usb"
    archive.mkdir()
    (archive / "acquisition.txt").write_text("synthetic source", encoding="utf-8")
    link = project / "local" / "linked-archive"
    try:
        link.symlink_to(archive, target_is_directory=True)
    except OSError:
        pytest.skip("Creating directory symbolic links requires platform privileges")
    before = snapshot(archive)
    with pytest.raises((ValueError, OSError)):
        publisher.publish(project, link / "publication", tools=configured)
    assert snapshot(archive) == before
    assert not log.exists()


def test_hard_linked_dita_source_is_refused_without_changing_either_copy(project, publisher):
    configured, log = tools(project)
    source = project / "docs/man/fr/gnu-astrolist.dita"
    other = project.parent / "synthetic-source.dita"
    shutil.copy2(source, other)
    source.unlink()
    try:
        os.link(other, source)
    except OSError:
        pytest.skip("Hard links unavailable on this filesystem")
    original = other.read_bytes()
    with pytest.raises((ValueError, OSError)):
        publisher.publish(project, project / "local/publication", tools=configured)
    assert other.read_bytes() == original
    assert source.read_bytes() == original
    assert not log.exists()


def test_changed_command_topic_reaches_dita_tools_man_and_texinfo(project, publisher):
    configured, log = tools(project)
    marker = "PUBLICATIONCONTENTREVISIONTEST"
    source = project / "docs/man/fr/gnu-astrolist.dita"
    text = source.read_text(encoding="utf-8")
    text = text.replace("</section>", f"<p>{marker}</p></section>", 1)
    source.write_text(text, encoding="utf-8")
    # Synchronise the already documented generated roff check before publication.
    from scripts import build_man_pages

    build_man_pages.build(project)
    output = project / "local" / "changed-publication"
    publisher.publish(project, output, languages=("fr",), tools=configured)
    invoked = calls(log)
    assert all(marker in call["text"] for call in invoked)
    assert any(marker in path.read_text(encoding="utf-8") for path in output.rglob("*.1"))
    assert any(marker in path.read_text(encoding="utf-8") for path in output.rglob("*.texi"))


def test_unsupported_language_is_refused_before_tools_run(project, publisher):
    configured, log = tools(project)
    with pytest.raises((ValueError, OSError)):
        publisher.publish(project, project / "local/publication", languages=("de",), tools=configured)
    assert not log.exists()


def test_cli_check_sources_uses_no_publication_tools(publisher, monkeypatch):
    inspected = []

    def check(root):
        inspected.append(root)
        return {"source_check": "synthetic test result"}

    def forbidden(*args, **kwargs):
        raise AssertionError("Source checking must not publish or run external tools")

    monkeypatch.setattr(publisher, "check_sources", check)
    monkeypatch.setattr(publisher, "publish", forbidden)
    assert publisher.main(["--check-sources"]) == 0
    assert len(inspected) == 1


def test_cli_reports_controlled_publication_failure(publisher, monkeypatch, tmp_path):
    def refuse(*args, **kwargs):
        raise ValueError("Synthetic publication refusal")

    configured = tmp_path / "tools.json"
    configured.write_text(json.dumps({"dita": [sys.executable],
                                      "texi2any": [sys.executable]}), encoding="utf-8")
    monkeypatch.setattr(publisher, "publish", refuse)
    status = publisher.main(["--output", "local/test-refused-publication",
                             "--language", "fr", "--tools", str(configured)])
    assert isinstance(status, int)
    assert status != 0


def test_font_and_style_edits_during_generation_use_frozen_resources_and_fail_cleanly(project, publisher):
    import hashlib

    configured, log = tools(project)
    font = project / "src/gnu_astrolist/data/fonts/DejaVuSans.ttf"
    style = project / "docs/publication/pdf/fo/attrs/custom.xsl"
    original_font = font.read_bytes()
    original_style = style.read_bytes()
    command = project / "docs/man/fr/gnu-astrolist.dita"
    marker = "FROZENFONTSTYLECONTENT"
    command.write_text(command.read_text(encoding="utf-8").replace(
        "</section>", f"<p>{marker}</p></section>", 1), encoding="utf-8")
    mutation = f'''
if role == 'dita' and kind == 'pdf':
    import hashlib
    from urllib.parse import urlsplit
    from urllib.request import url2pathname
    config = ET.parse(Path(option('-Dargs.fo.userconfig'))).getroot()
    font_paths = [Path(url2pathname(urlsplit(node.attrib['embed-url']).path))
                  for node in config.iter('font')]
    style_path = Path(option('-Dcustomization.dir')) / 'fo/attrs/custom.xsl'
    resource_record = dict(font_paths=[str(path) for path in font_paths],
                           font_sha256=[hashlib.sha256(path.read_bytes()).hexdigest() for path in font_paths],
                           style_path=str(style_path),
                           style_sha256=hashlib.sha256(style_path.read_bytes()).hexdigest())
    with Path(log).with_name('resources.jsonl').open('a', encoding='utf-8') as resource_log:
        resource_log.write(json.dumps(resource_record) + '\\n')
    Path({str(font)!r}).write_bytes(b'SYNTHETIC CONCURRENT FONT EDIT')
    Path({str(style)!r}).write_bytes(b'SYNTHETIC CONCURRENT STYLE EDIT')

'''
    executable = log.parent / "converter.py"
    executable.write_text(FAKE_TOOL.replace("with Path(log).open(", mutation + "with Path(log).open(", 1), encoding="utf-8")
    output = project / "local/font-style-drift"
    with pytest.raises(publisher.PublicationError) as refused:
        publisher.publish(project, output, tools=configured)
    report = json.loads((output / "publication.json").read_text(encoding="utf-8"))
    assert report == refused.value.report
    assert report["complete"] is False
    assert {font.relative_to(project).as_posix(), style.relative_to(project).as_posix()} <= set(
        report["source_changed_during_publication"])
    resources = calls(log.with_name("resources.jsonl"))
    assert len(resources) == 2  # French edits cannot affect the later English PDF.
    for record in resources:
        paths = [Path(name) for name in record["font_paths"]]
        assert all(path.is_relative_to(output / ".work") for path in paths)
        assert Path(record["style_path"]).is_relative_to(output / ".work")
        assert hashlib.sha256(original_font).hexdigest() in record["font_sha256"]
        assert record["style_sha256"] == hashlib.sha256(original_style).hexdigest()
    invoked = calls(log)
    assert len(invoked) == 6
    assert all(marker in call["text"] for call in invoked if "/fr/" in Path(call["input"]).as_posix())
    assert marker in (output / "fr/man/man1/gnu-astrolist.1").read_text(encoding="utf-8")
    for language in ("fr", "en"):
        assert all(report["languages"][language][name]["status"] == "generated"
                   for name in ("pdf", "html5", "man", "info"))
    assert "Traceback" not in str(refused.value)


def test_topic_added_to_live_map_during_generation_preserves_snapshot_and_reports_drift(project, publisher):
    import hashlib

    configured, log = tools(project)
    command = project / "docs/man/fr/gnu-astrolist.dita"
    mapping = project / "docs/publication/manual-fr.ditamap"
    added = project / "docs/dita/fr/added-during-publication.dita"
    marker = "FROZENCONTENTBEFORECONCURRENTEDIT"
    replacement = "LIVEONLYAFTERGENERATIONSTARTED"
    command.write_text(command.read_text(encoding="utf-8").replace(
        "</section>", f"<p>{marker}</p></section>", 1), encoding="utf-8")
    original_command_sha256 = hashlib.sha256(command.read_bytes()).hexdigest()
    mutation = f'''
if role == 'dita' and kind == 'pdf':
    live_command = Path({str(command)!r})
    live_command.write_text(live_command.read_text(encoding='utf-8').replace({marker!r}, {replacement!r}), encoding='utf-8')
    added = Path({str(added)!r})
    added.write_text('<topic id="added-during-publication" xml:lang="fr-CA"><title>Added topic</title><body><p>ADDED_DURING_PUBLICATION</p></body></topic>', encoding='utf-8')
    live_map = Path({str(mapping)!r})
    changed_map = ET.parse(live_map).getroot()
    ET.SubElement(changed_map, 'topicref', dict(href='../dita/fr/added-during-publication.dita', format='dita'))
    live_map.write_bytes(ET.tostring(changed_map, encoding='utf-8'))

'''
    executable = log.parent / "converter.py"
    executable.write_text(FAKE_TOOL.replace("with Path(log).open(", mutation + "with Path(log).open(", 1), encoding="utf-8")
    output = project / "local/map-drift"
    with pytest.raises(publisher.PublicationError) as refused:
        publisher.publish(project, output, languages=("fr",), tools=configured)
    report = json.loads((output / "publication.json").read_text(encoding="utf-8"))
    assert report == refused.value.report
    assert report["complete"] is False
    assert {mapping.relative_to(project).as_posix(), command.relative_to(project).as_posix()} <= set(
        report["source_changed_during_publication"])
    assert added.is_file()
    assert replacement in command.read_text(encoding="utf-8")
    assert report["languages"]["fr"]["source_sha256"][command.relative_to(project).as_posix()] == original_command_sha256
    assert added.relative_to(project).as_posix() not in report["languages"]["fr"]["source_sha256"]
    invoked = calls(log)
    assert [call["kind"] for call in invoked] == ["pdf", "html5", "info"]
    for call in invoked:
        assert marker in call["text"]
        assert replacement not in call["text"]
        assert "ADDED_DURING_PUBLICATION" not in call["text"]
    roff = (output / "fr/man/man1/gnu-astrolist.1").read_text(encoding="utf-8")
    assert marker in roff
    assert replacement not in roff
    assert "ADDED_DURING_PUBLICATION" not in roff
    assert all(report["languages"]["fr"][name]["status"] == "generated"
               for name in ("pdf", "html5", "man", "info"))
    assert "Traceback" not in str(refused.value)
