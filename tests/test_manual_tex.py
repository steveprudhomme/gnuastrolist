# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check the compatibility entry point without running publication tools."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from scripts import build_manual_tex as legacy


@pytest.mark.parametrize(('arguments', 'expected'), [
    ([], []),
    (['--check'], ['--check-sources']),
    (['--check-sources'], ['--check-sources']),
    (['--language', 'en', '--output', 'local/example'],
     ['--language', 'en', '--output', 'local/example']),
    (['--check', '--language', 'fr'], ['--check-sources', '--language', 'fr']),
])
def test_legacy_entry_point_delegates(arguments, expected, monkeypatch, capsys):
    received = []

    def publish(argv):
        received.append(argv)
        return 2

    monkeypatch.setattr(legacy.publish_manual, 'main', publish)
    original = list(arguments)
    assert legacy.main(arguments) == 2
    assert received == [expected]
    assert arguments == original
    message = capsys.readouterr().err
    assert 'build_manual_tex.py' in message
    assert 'publish_manual.py' in message
    assert 'aucun appel LaTeX' in message


def test_legacy_entry_point_reads_process_arguments(monkeypatch):
    monkeypatch.setattr(sys, 'argv', ['build_manual_tex.py', '--check'])
    received = []
    monkeypatch.setattr(legacy.publish_manual, 'main', lambda argv: received.append(argv) or 0)
    assert legacy.main() == 0
    assert received == [['--check-sources']]


def test_legacy_help_runs_as_standalone_script():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, '-B', '-X', 'utf8', str(root / 'scripts/build_manual_tex.py'), '--help'],
        cwd=root, capture_output=True, text=True, encoding='utf-8', check=False,
    )
    assert result.returncode == 0
    assert '--check-sources' in result.stdout
    assert '--output' in result.stdout
    assert 'Ancien nom build_manual_tex.py' in result.stderr
