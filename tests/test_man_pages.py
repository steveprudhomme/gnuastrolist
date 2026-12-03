# SPDX-FileCopyrightText: 2026 Steve Prud'Homme
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check public manual options and examples without calculations or writes."""

import re
import shlex
from pathlib import Path
from unittest.mock import patch

import pytest

from gnu_astrolist import cache_admin, cli

ROOT = Path(__file__).resolve().parents[1]
MAN = ROOT / "docs" / "man"
OPTION = re.compile(r"(?<![\w-])(?:--[a-z][a-z0-9-]*|-h)\b")


def page(command, language):
    return (MAN / language / "man1" / f"{command}.1").read_text(encoding="utf-8")


def plain_roff(text):
    return text.replace(r"\-", "-").replace(r"\e", "\\")


def option_entries(text):
    section = text.split('.SH "OPTIONS"\n', 1)[1].split("\n.SH ", 1)[0]
    return set(OPTION.findall("\n".join(re.findall(r'^\.B (.*)$', section, re.M))))


def examples(text):
    blocks = re.findall(r"^\.nf\n(.*?)^\.fi$", text, re.M | re.S)
    return [shlex.split(plain_roff(block).replace("\\\n", " ")) for block in blocks]


@pytest.mark.parametrize("language", ["fr", "en"])
@pytest.mark.parametrize("command", ["gnu-astrolist", "gnu-astrolist-cache"])
def test_manual_documents_exact_public_options(command, language, capsys):
    main = cli.main if command == "gnu-astrolist" else cache_admin.main
    with pytest.raises(SystemExit) as stopped:
        main(["--help"])
    assert stopped.value.code == 0
    help_text = capsys.readouterr().out
    documented = option_entries(plain_roff(page(command, language)))
    assert documented == set(OPTION.findall(help_text))


@pytest.mark.parametrize("command", ["gnu-astrolist", "gnu-astrolist-cache"])
def test_manual_examples_are_identical_in_both_languages(command):
    assert examples(page(command, "fr")) == examples(page(command, "en"))
    assert examples(page(command, "fr"))


def test_observation_examples_parse_and_validate_without_network_or_outputs():
    parser = cli.build_parser()
    for command in examples(page("gnu-astrolist", "en")):
        assert command.pop(0) == "gnu-astrolist"
        args = parser.parse_args(command)
        cli._validate_arguments(args)
        assert args.offline
        assert not args.overwrite
        assert args.seestar_path is None
        for output in (args.output_txt, args.output_pdf):
            if output is not None:
                assert output.parts[0] == "local"


def test_cache_examples_parse_without_applying_retention(capsys):
    for command in examples(page("gnu-astrolist-cache", "en")):
        assert command.pop(0) == "gnu-astrolist-cache"
        result = cache_admin.RetentionResult((), (), "--apply" in command)
        with patch.object(cache_admin, "retain_cache", return_value=result) as retained:
            assert cache_admin.main(command) == 0
        assert retained.call_args.args == (Path("local/catalog-cache"),)
        assert retained.call_args.kwargs == {
            "keep": 2,
            "apply": result.applied,
            "seestar_root": None,
        }
    capsys.readouterr()
