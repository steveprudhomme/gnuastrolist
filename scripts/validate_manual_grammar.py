# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Validate DITA against a separately obtained local OASIS Base RELAX NG grammar."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from .manual_sources import parse_xml
else:
    from manual_sources import parse_xml


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--grammar-dir', type=Path, required=True)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(argv)
    try:
        from lxml import etree
    except ImportError:
        print('Validation non exécutée : lxml est absent de cet environnement.')
        return 2
    validators = {kind: etree.RelaxNG(etree.parse(str(args.grammar_dir / filename),
                                               etree.XMLParser(no_network=True, resolve_entities=False)))
                  for kind, filename in (('topic', 'basetopic.rng'), ('map', 'basemap.rng'))}
    paths = sorted((args.root / 'docs').rglob('*.dita')) + sorted((args.root / 'docs').rglob('*.ditamap'))
    results = []
    for path in paths:
        parse_xml(path)  # Reject custom entity declarations before lxml reads it.
        document = etree.parse(str(path), etree.XMLParser(load_dtd=False, no_network=True, resolve_entities=False))
        kind = 'map' if path.suffix == '.ditamap' else 'topic'
        validator = validators[kind]
        valid = validator.validate(document)
        results.append({'path': path.relative_to(args.root).as_posix(),
                        'sha256': hashlib.sha256(path.read_bytes()).hexdigest(), 'valid': valid})
        if not valid:
            results[-1]['error'] = str(validator.error_log)
    print(json.dumps({'grammar': 'local OASIS DITA 1.3 Base RELAX NG',
                      'files': results, 'valid': bool(paths) and all(item['valid'] for item in results)}, indent=2))
    return 0 if paths and all(item['valid'] for item in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
