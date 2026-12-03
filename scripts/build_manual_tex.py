# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Compatibility entry point for DITA publication; never invoke LaTeX."""
from __future__ import annotations

import sys

if __package__:
    from . import publish_manual
else:
    import publish_manual


def main(argv: list[str] | None = None) -> int:
    arguments = list(sys.argv[1:] if argv is None else argv)
    arguments = ['--check-sources' if argument == '--check' else argument
                 for argument in arguments]
    print('Ancien nom build_manual_tex.py : utiliser publish_manual.py. '
          '--check devient --check-sources; aucun appel LaTeX.', file=sys.stderr)
    return publish_manual.main(arguments)


if __name__ == '__main__':
    raise SystemExit(main())
