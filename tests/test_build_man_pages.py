# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Exercise DITA reconstruction, read-only checking, and source/output guards."""

import os
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts import build_man_pages as builder

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def project(tmp_path):
    shutil.copytree(ROOT / "docs" / "man", tmp_path / "docs" / "man")
    return tmp_path


def snapshot(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_committed_outputs_match_dita_sources_without_writing():
    assert builder.build(ROOT, check=True)


def test_check_reports_missing_or_changed_pages_without_writing(project):
    outputs, _ = builder.reconstruction(project)
    first, second = list(outputs)[:2]
    first.unlink()
    second.write_text("stale page", encoding="utf-8")
    before = snapshot(project)
    assert not builder.build(project, check=True)
    assert snapshot(project) == before
    assert builder.build(project)
    assert builder.build(project, check=True)
    assert all(path.read_bytes() == data for path, data in outputs.items())


def test_dita_uses_distinct_topics_real_sections_and_option_definitions(project):
    outputs, sources = builder.reconstruction(project)
    assert len(outputs) == 4
    assert len(sources) == 6
    ids = set()
    for path, data in sources.items():
        kind = "map" if path.suffix == ".ditamap" else "topic"
        node = builder.parse_xml(data, kind)
        assert node.get("id") not in ids
        ids.add(node.get("id"))
        assert node.get(builder.XML_LANG) in {"fr-CA", "en"}
        if kind == "topic":
            assert node.findall("body/section/dl/dlentry/dt")
            assert node.findall("body/section/pre")
            assert len(node.findall("body/section")) == 12


def test_roff_escapes_requests_backslashes_and_cli_hyphens():
    assert builder.roff_text(".so danger\n'break\n--help C:\\data") == (
        r"\&.so danger" + "\n" + r"\&'break" + "\n" + r"\-\-help C:\edata"
    )
    with pytest.raises(ValueError, match="contrôle"):
        builder.roff_text("bad\x00data")


@pytest.mark.parametrize("change", ["language", "metadata", "section", "block", "map-path", "entity", "attribute"])
def test_invalid_sources_refuse_all_publication(project, change):
    path = project / "docs/man/en/gnu-astrolist.dita"
    text = path.read_text(encoding="utf-8")
    if change == "language":
        text = text.replace('xml:lang="en"', 'xml:lang="fr"')
    elif change == "metadata":
        text = text.replace('content="2026-12-03"', 'content="2026-02-30"')
    elif change == "section":
        text = text.replace("<title>OPTIONS</title>", "<title>UNEXPECTED</title>")
    elif change == "block":
        text = text.replace("</body>", "<unknown>lost text</unknown></body>")
    elif change == "entity":
        text = text.replace("<topic ", '<!ENTITY injected "unsafe"><topic ', 1)
    elif change == "attribute":
        text = text.replace("<body>", '<body unsupported="silent-loss">')
    else:
        path = project / "docs/man/manual-en.ditamap"
        text = path.read_text(encoding="utf-8").replace('href="en/', 'href="../en/', 1)
    path.write_text(text, encoding="utf-8")
    before = snapshot(project)
    with pytest.raises((ValueError, ET.ParseError)):
        builder.build(project)
    assert snapshot(project) == before


@pytest.mark.parametrize("part", ["source", "output"])
def test_hard_links_are_refused_and_external_content_preserved(project, part):
    target = project / "docs/man/en/gnu-astrolist.dita"
    if part == "output":
        target = project / "docs/man/en/man1/gnu-astrolist.1"
    external = project / "external.txt"
    external.write_bytes(target.read_bytes())
    target.unlink()
    try:
        os.link(external, target)
    except OSError:
        pytest.skip("Hard links unavailable on this filesystem")
    original = external.read_bytes()
    with pytest.raises(ValueError, match="liens physiques"):
        builder.build(project)
    assert external.read_bytes() == original


@pytest.mark.parametrize("part", ["source", "output"])
def test_symbolic_links_are_refused(project, part):
    target = project / "docs/man/en/gnu-astrolist.dita"
    if part == "output":
        target = project / "docs/man/en/man1/gnu-astrolist.1"
    external = project / "external.txt"
    external.write_bytes(target.read_bytes())
    target.unlink()
    try:
        target.symlink_to(external)
    except OSError:
        pytest.skip("Creating symbolic links requires platform privileges")
    original = external.read_bytes()
    with pytest.raises(ValueError, match="symbolique"):
        builder.build(project)
    assert external.read_bytes() == original


def test_failed_replacement_preserves_old_page_and_removes_staging(project, monkeypatch):
    target = project / "docs/man/en/man1/gnu-astrolist.1"
    target.write_text("old page", encoding="utf-8")
    before = snapshot(project)

    def refuse(*args):
        raise OSError("Simulated replacement failure")

    monkeypatch.setattr(builder.os, "replace", refuse)
    with pytest.raises(OSError, match="Simulated"):
        builder.build(project)
    assert snapshot(project) == before
    assert not list(project.rglob(".man-*.tmp"))


def test_staging_failure_preserves_all_outputs(project, monkeypatch):
    outputs, _ = builder.reconstruction(project)
    for target in outputs:
        target.write_text("old page", encoding="utf-8")
    before = snapshot(project)
    original = builder.tempfile.mkstemp
    calls = 0

    def fail_second(*args, **kwargs):
        nonlocal calls
        calls += 1
        if calls == 2:
            raise OSError("Simulated staging failure")
        return original(*args, **kwargs)

    monkeypatch.setattr(builder.tempfile, "mkstemp", fail_second)
    with pytest.raises(OSError, match="Simulated"):
        builder.build(project)
    assert snapshot(project) == before
    assert not list(project.rglob(".man-*.tmp"))


def test_changed_source_during_staging_refuses_publication(project, monkeypatch):
    outputs, sources = builder.reconstruction(project)
    first_target = next(iter(outputs))
    first_target.write_text("old page", encoding="utf-8")
    original = builder.tempfile.mkstemp
    source = next(iter(sources))

    def change_source(*args, **kwargs):
        source.write_bytes(source.read_bytes() + b"\n")
        return original(*args, **kwargs)

    monkeypatch.setattr(builder.tempfile, "mkstemp", change_source)
    with pytest.raises(ValueError, match="Source modifiée"):
        builder.build(project)
    assert first_target.read_text(encoding="utf-8") == "old page"
    assert not list(project.rglob(".man-*.tmp"))


def test_future_revision_date_is_rendered_without_changing_generator(project):
    source = project / "docs/man/en/gnu-astrolist.dita"
    source.write_text(
        source.read_text(encoding="utf-8").replace('content="2026-12-03"', 'content="2027-04-19"'),
        encoding="utf-8",
    )
    assert builder.build(project)
    output = project / "docs/man/en/man1/gnu-astrolist.1"
    assert '.TH GNU-ASTROLIST 1 "2027-04-19"' in output.read_text(encoding="utf-8")


@pytest.mark.parametrize("revision", ["20261203", "2026-02-30", "not-a-date", '2026-12-03&quot; .so unsafe'])
def test_invalid_or_injected_revision_date_preserves_outputs(project, revision):
    source = project / "docs/man/en/gnu-astrolist.dita"
    source.write_text(
        source.read_text(encoding="utf-8").replace('content="2026-12-03"', f'content="{revision}"'),
        encoding="utf-8",
    )
    before = snapshot(project)
    with pytest.raises(ValueError):
        builder.build(project)
    assert snapshot(project) == before


def test_missing_man_directory_is_created_only_when_building(project):
    directory = project / "docs/man/en/man1"
    shutil.rmtree(directory)
    before = snapshot(project)
    assert not builder.build(project, check=True)
    assert snapshot(project) == before
    assert not directory.exists()
    assert builder.build(project)
    assert directory.is_dir()
    assert builder.build(project, check=True)


def test_cli_check_is_read_only_and_has_no_output_path_option(project, monkeypatch):
    monkeypatch.setattr(builder, "ROOT", project)
    # build's default is deliberately fixed at module load; intercept only the root.
    original = builder.build
    monkeypatch.setattr(builder, "build", lambda **kwargs: original(project, **kwargs))
    before = snapshot(project)
    assert builder.main(["--check"]) == 0
    target = project / "docs/man/en/man1/gnu-astrolist.1"
    target.unlink()
    missing = snapshot(project)
    assert builder.main(["--check"]) == 1
    assert snapshot(project) == missing
    with pytest.raises(SystemExit) as stopped:
        builder.main(["--output", "arbitrary.1"])
    assert stopped.value.code == 2
    assert len(before) == len(missing) + 1
