# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Vérifie les paires documentaires sans prétendre certifier leur rédaction."""
from __future__ import annotations

import json
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]


def _path(root: Path, name: str) -> Path:
    path = PurePosixPath(name)
    if path.is_absolute() or '..' in path.parts or '\\' in name or ':' in name:
        raise ValueError('Chemin documentaire invalide')
    candidate = root / name
    if not candidate.resolve().is_relative_to(root.resolve()):
        raise ValueError('Lien documentaire hors du projet')
    return candidate


def check(root: Path) -> list[str]:
    """Contrôle les paires et renvois connus; aucune preuve de lisibilité."""
    root = Path(root)
    inventory = json.loads((root / 'docs/redaction/migration.json').read_text(encoding='utf-8'))
    errors = []
    seen = set()
    for record in inventory['records']:
        source, english = record['source'], record['english']
        if source in seen:
            errors.append(f'Document répété : {source}')
        seen.add(source)
        left, right = _path(root, source), _path(root, english)
        if not left.is_file() or not right.is_file():
            errors.append(f'Paire manquante : {source} / {english}')
            continue
        texts = [p.read_text(encoding='utf-8') for p in (left, right)]
        if any('\ufffd' in value for value in texts):
            errors.append(f'Caractère de remplacement : {source}')
        if record['mode'] == 'bilingual_inline':
            if not any(word in texts[0] for word in ('English', 'Problem', 'Sources', 'French')):
                errors.append(f'Anglais en ligne absent : {source}')
        elif record['mode'] == 'language_pair':
            if right.name not in texts[0] or left.name not in texts[1]:
                errors.append(f'Navigation de langue absente : {source}')
    # Les nouveaux guides ne doivent pas échapper à la règle des deux langues.
    for directory in (root / 'docs', root / 'changes', root / 'requirements'):
        if not directory.is_dir():
            continue
        for path in directory.rglob('*.md'):
            name = path.relative_to(root).as_posix()
            if name in seen or path.name.endswith(('.en.md', '.fr.md')):
                continue
            english = path.with_name(path.stem + '.en.md')
            if not english.is_file():
                errors.append(f'Nouvelle traduction manquante : {name}')
    return errors


def main() -> int:
    try:
        errors = check(ROOT)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'Contrôle documentaire refusé : {exc}')
        return 2
    if errors:
        print('\n'.join(errors))
        return 1
    print('Paires documentaires : OK. Les revues humaines et normatives restent distinctes.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
