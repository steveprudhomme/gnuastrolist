# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Régressions de paires documentaires dans des copies synthétiques."""
import json

import pytest

from scripts.check_documentation import check


@pytest.fixture
def project(tmp_path):
    folder = tmp_path / 'docs/redaction'
    folder.mkdir(parents=True)
    (folder / 'migration.json').write_text(json.dumps({'records': [{
        'source':'README.md', 'english':'README.en.md', 'mode':'language_pair',
    }]}), encoding='utf-8')
    (tmp_path / 'README.md').write_text('[English](README.en.md)\nTexte synthétique.', encoding='utf-8')
    (tmp_path / 'README.en.md').write_text('[Français](README.md)\nSynthetic text.', encoding='utf-8')
    return tmp_path


def test_complete_pair_is_read_only(project):
    before = {p: p.read_bytes() for p in project.rglob('*') if p.is_file()}
    assert check(project) == []
    assert all(path.read_bytes() == data for path, data in before.items())


def test_missing_translation_is_not_a_success(project):
    (project / 'README.en.md').unlink()
    assert any('Paire manquante' in error for error in check(project))


def test_unlinked_translation_is_reported(project):
    (project / 'README.en.md').write_text('Unlinked translation.', encoding='utf-8')
    assert any('Navigation' in error for error in check(project))


def test_manifest_cannot_read_outside_project(project):
    path = project / 'docs/redaction/migration.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    data['records'][0]['english'] = '../private.md'
    path.write_text(json.dumps(data), encoding='utf-8')
    with pytest.raises(ValueError, match='Chemin documentaire invalide'):
        check(project)


def test_inline_form_must_contain_english(project):
    path = project / 'docs/redaction/migration.json'
    path.write_text(json.dumps({'records':[{
        'source':'form.md', 'english':'form.md', 'mode':'bilingual_inline',
    }]}), encoding='utf-8')
    (project / 'form.md').write_text('Une seule langue.', encoding='utf-8')
    assert any('Anglais' in error for error in check(project))


def test_new_guide_also_requires_translation(project):
    (project / 'docs/new-guide.md').write_text('Guide nouveau.', encoding='utf-8')
    assert any('Nouvelle traduction' in error for error in check(project))
