# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Offline reconstruction and safety contracts for the bilingual DITA export."""
from __future__ import annotations

import json
import os
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from scripts import build_dita_manual as dita


@pytest.fixture
def project(tmp_path):
    for language in ("fr", "en"):
        for source in dita.SOURCES:
            name = source if language == "fr" else source[:-3] + ".en.md"
            path = tmp_path / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"# {language} {Path(source).stem}\n\nPlain text.\n", encoding="utf-8")
    return tmp_path


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_bilingual_content_and_reconstruction_are_lossless(project):
    image = project / "docs/image.svg"
    image.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>', encoding="utf-8")
    for language in ("fr", "en"):
        name = "README.md" if language == "fr" else "README.en.md"
        dest = "INSTALL.md" if language == "fr" else "INSTALL.en.md"
        (project / name).write_text(
            f"# {language} title\n\nText **strong** and *emphasis* with `--max-altitude`.\n\n"
            "## Coordinate limits\n\n"
            "```powershell\ncommand --lat 45 --max-altitude 80\n  indented & <literal>\n```\n\n"
            "- first\n  - child\n- second\n\n3. third\n4. fourth\n\n"
            "| Option | Unit |\n| --- | --- |\n| `--max-altitude` | degrees |\n\n"
            f"[Install]({dest}) and [section](#coordinate-limits).\n\n"
            "[Web](https://example.org/help)\n\n![Synthetic diagram](docs/image.svg)\n",
            encoding="utf-8")
    before = {name: value for name, value in snapshot(project).items()}
    assert dita.build(project) == 30
    for language in ("fr", "en"):
        topic = ET.parse(project / f"docs/dita/{language}/README.dita").getroot()
        assert topic.attrib[dita.XML_LANG] == ("fr-CA" if language == "fr" else "en")
        assert topic.find(".//pre").text == (
            "command --lat 45 --max-altitude 80\n  indented & <literal>\n")
        assert topic.find(".//ul/li/ul/li/p").text == "child"
        assert ["".join(cell.itertext()) for cell in topic.findall(".//stentry")] == [
            "Option", "Unit", "--max-altitude", "degrees"]
        assert topic.find(".//ol").attrib["outputclass"] == "start-3"
        assert topic.find(".//image/alt").text == "Synthetic diagram"
        assert topic.find(".//image").attrib["href"] == "../../image.svg"
        assert topic.find(".//xref").attrib["href"] == f"INSTALL.dita#topic-{language}-install"
        assert topic.find(".//xref[@scope='external']").attrib["href"] == "https://example.org/help"
        root = ET.parse(project / f"docs/dita/manual-{language}.ditamap").getroot()
        assert len(root.findall(".//topicref")) == 15
        assert {p.attrib["outputclass"] for p in root.findall("topichead")} == set(dita.GROUPS)
        assert root.find("topichead[@outputclass='reference']/topicref[@href='"
                         + language + "/GUIDE_UTILISATEUR.dita']") is not None
        assert root.find("topichead[@outputclass='explanation']/topicref[@href='"
                         + language + "/README.dita']") is not None
    manifest = json.loads((project / "docs/dita/manifest.json").read_text(encoding="utf-8"))
    assert len(manifest["topics"]) == 30
    assert manifest["inputs"]["docs/image.svg"] == dita.digest(image.read_bytes())
    for name, data in before.items():
        assert (project / name).read_bytes() == data
    full = snapshot(project)
    assert dita.build(project, check=True) == 30
    assert snapshot(project) == full
    dita.build(project)
    assert snapshot(project) == full


@pytest.mark.parametrize("text", [
    "[Missing](missing.md)", "[Missing](INSTALL.md#no-heading)", "![ ](docs/image.svg)",
    "> unsupported quotation", "<div>unsupported HTML</div>", "---", "[Unsafe](file:///tmp/file)",
    '[Title](INSTALL.md "unsupported title")', "![Remote](https://example.org/a.svg)",
    "|a|b|\n|---|---|\n|one|two|dropped|", "|a|b|\n|---|---|\n|missing|",
])
def test_missing_or_unsupported_content_fails_before_writes(project, text):
    source = project / "README.md"
    source.write_text("# Title\n\n" + text + "\n", encoding="utf-8")
    before = snapshot(project)
    with pytest.raises((ValueError, FileNotFoundError)):
        dita.build(project)
    assert snapshot(project) == before


def test_readonly_check_missing_outputs_creates_nothing(project):
    before = snapshot(project)
    with pytest.raises(ValueError, match="missing or out of date"):
        dita.build(project, check=True)
    assert snapshot(project) == before
    assert not (project / "docs/dita").exists()


@pytest.mark.parametrize("filename", [
    "README.md", "docs/dita/fr/README.dita", "docs/dita/manual-en.ditamap", "docs/dita/manifest.json",
])
def test_check_detects_drift_without_repair(project, filename):
    dita.build(project)
    path = project / filename
    path.write_bytes(path.read_bytes() + b"\nchanged\n")
    before = snapshot(project)
    with pytest.raises(ValueError, match="missing or out of date"):
        dita.build(project, check=True)
    assert snapshot(project) == before


def test_unknown_generated_file_is_not_removed(project):
    dita.build(project)
    (project / "docs/dita/fr/extra.dita").write_text("private", encoding="utf-8")
    before = snapshot(project)
    with pytest.raises(ValueError, match="Unexpected generated file"):
        dita.build(project)
    assert snapshot(project) == before


@pytest.mark.parametrize("location", ["README.md", "docs/dita/fr/README.dita"])
def test_hardlinked_source_or_output_is_refused(project, location):
    dita.build(project)
    path = project / location
    alias = project / "alias"
    os.link(path, alias)
    original = path.read_bytes()
    with pytest.raises(ValueError, match="liens physiques"):
        dita.build(project)
    assert path.read_bytes() == alias.read_bytes() == original


def test_linked_output_directory_is_refused(project):
    real = project / "elsewhere"
    real.mkdir()
    alias = project / "docs/dita"
    try:
        alias.symlink_to(real, target_is_directory=True)
    except OSError:
        pytest.skip("Creating a symlink requires Windows permission")
    with pytest.raises(ValueError, match="symbolique|jonction"):
        dita.build(project)
    assert list(real.iterdir()) == []


def test_source_link_outside_project_is_refused(project, tmp_path_factory):
    outside = tmp_path_factory.mktemp("outside") / "secret.md"
    outside.write_text("Not a source", encoding="utf-8")
    (project / "README.md").write_text(
        f"# Title\n\n[Outside]({outside.as_uri()})\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported remote link"):
        dita.build(project)
    assert not (project / "docs/dita").exists()


def test_duplicate_heading_ids_and_cross_topic_anchor(project):
    (project / "README.md").write_text(
        "# Title\n\n## Same\n\nfirst\n\n## Same\n\nsecond\n\n[Go](#same-1)\n", encoding="utf-8")
    (project / "INSTALL.md").write_text(
        "# Install\n\n[Read](README.md#same-1)\n", encoding="utf-8")
    dita.build(project)
    root = ET.parse(project / "docs/dita/fr/README.dita").getroot()
    assert [p.attrib["id"] for p in root.findall(".//section")] == ["s-same", "s-same-1"]
    target = ET.parse(project / "docs/dita/fr/INSTALL.dita").getroot()
    assert target.find(".//xref").attrib["href"] == "README.dita#topic-fr-readme/s-same-1"


@pytest.mark.parametrize("defect", ["id", "link", "map"])
def test_xml_consistency_rejects_invalid_generated_plan(project, defect):
    converter = dita.Converter(project)
    outputs = converter.plan()
    path = project / "docs/dita/fr/README.dita"
    root = ET.fromstring(outputs[path])
    if defect == "id":
        ET.SubElement(root.find("body"), "section", {"id": root.attrib["id"]})
    elif defect == "link":
        ET.SubElement(root.find("body"), "xref", {"format": "dita", "href": "missing.dita"})
    else:
        del outputs[project / "docs/dita/manual-fr.ditamap"]
    outputs[path] = dita.serialise(root, "topic")
    with pytest.raises(ValueError):
        dita.validate_xml(outputs)


def test_main_reports_failure_and_success(project, monkeypatch, capsys):
    original = dita.build
    monkeypatch.setattr(dita, "build", lambda **kwargs: original(project, **kwargs))
    assert dita.main(["--check"]) == 2
    assert "DITA:" in capsys.readouterr().err
    assert dita.main([]) == 0
    assert "30 topics rebuilt" in capsys.readouterr().out
    assert dita.main(["--check"]) == 0


def test_lf_and_crlf_inputs_reconstruct_identically_without_changing_sources(project):
    resources = {
        "docs/example.svg": b'<svg xmlns="http://www.w3.org/2000/svg">\n</svg>\n',
        "docs/example.json": b'{\n  "value": 80\n}\n',
        "docs/example.py": b'print("example")\n',
        "docs/example.txt": b"Text\nSecond line\n",
        "LICENSE": b"Synthetic licence example\nNo real licence replaced\n",
        "docs/example.png": b"\x89PNG\r\n\x1a\nsynthetic\r\n",
    }
    for name, data in resources.items():
        (project / name).write_bytes(data)
    (project / "README.md").write_text(
        "# Example\n\n" + "\n\n".join(f"[Resource]({name})" for name in resources) + "\n",
        encoding="utf-8")
    dita.build(project)
    expected = snapshot(project / "docs/dita")
    sources = [path for path in project.rglob("*") if path.is_file()
               and not path.is_relative_to(project / "docs/dita")]
    for path in sources:
        if path.suffix in dita.UTF8_TEXT_SUFFIXES or path.name == "LICENSE":
            canonical = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
            path.write_bytes(canonical.replace(b"\n", b"\r\n"))
    crlf_sources = {path: path.read_bytes() for path in sources}
    assert dita.build(project, check=True) == 30
    assert snapshot(project / "docs/dita") == expected
    dita.build(project)
    assert snapshot(project / "docs/dita") == expected
    assert all(path.read_bytes() == data for path, data in crlf_sources.items())
    manifest = json.loads((project / "docs/dita/manifest.json").read_text(encoding="utf-8"))
    assert manifest["inputs"]["docs/example.png"] == dita.digest(resources["docs/example.png"])
