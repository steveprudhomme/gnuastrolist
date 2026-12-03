# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Use a locally extracted Texinfo Perl package through an existing WSL distro."""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path, PureWindowsPath

ROOT = Path(__file__).resolve().parents[1]


def as_wsl_path(value: str) -> str:
    path = PureWindowsPath(value)
    if path.drive:
        if len(path.drive) != 2 or path.drive[1] != ':':
            raise ValueError('UNC paths are not supported by this local wrapper')
        return '/mnt/' + path.drive[0].lower() + '/' + '/'.join(path.parts[1:])
    return value


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True, help='Local extraction root containing usr/bin/texi2any')
    parser.add_argument('--distribution', default='Ubuntu')
    args, forwarded = parser.parse_known_args(argv)
    base = as_wsl_path(str((args.root.resolve() / 'usr')))
    arguments = []
    for value in forwarded:
        if value.startswith('--output='):
            value = '--output=' + as_wsl_path(value.split('=', 1)[1])
        elif not value.startswith('-'):
            value = as_wsl_path(value)
        arguments.append(value)
    command = ['wsl.exe', '-d', args.distribution, '--', 'env', 'TEXINFO_XS=omit',
               f'PERL5LIB={base}/share/texinfo/lib/lib:{base}/share/texi2any:{base}/share/perl5',
               'perl', f'{base}/bin/texi2any', *arguments]
    return subprocess.run(command, check=False).returncode


if __name__ == '__main__':
    raise SystemExit(main())
