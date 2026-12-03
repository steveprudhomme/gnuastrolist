# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Assemble the two DITA maps used by all manual publication formats."""
import argparse
import sys
import xml.etree.ElementTree as ET

if __package__:
    from .manual_sources import build_maps
else:
    from manual_sources import build_maps


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(argv)
    try:
        build_maps(check=args.check)
    except (OSError, ValueError, KeyError, ET.ParseError) as error:
        print(f'Cartes DITA refusées : {error}', file=sys.stderr)
        return 2
    print('Cartes de publication DITA : OK')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
