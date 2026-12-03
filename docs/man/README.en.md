# Read the command manuals

[Version française](README.md)

## What these pages contain

`man` pages are command manuals written in the structured roff text format.
Section `1` identifies user commands in the Unix manual system.
Each page describes options, examples, files, diagnostics, and limitations.

| Command | Français | English |
| --- | --- | --- |
| `gnu-astrolist` | [French manual](fr/man1/gnu-astrolist.1) | [English manual](en/man1/gnu-astrolist.1) |
| `gnu-astrolist-cache` | [French manual](fr/man1/gnu-astrolist-cache.1) | [English manual](en/man1/gnu-astrolist-cache.1) |

All four files are self-contained; no roff `.so` alias is needed.
Language versions describe the same options, values, and examples.
The English translation does not deliver an English interface.
Command examples stay identical in both languages.
Current diagnostic labels are preserved, then explained.

## Publish with the complete manual

The [common publication process](../PUBLICATION.en.md) produces PDF, HTML5, man pages, and GNU Info from the same DITA topics.
PDF2 and Apache FOP produce PDF; the current pipeline does not use LaTeX.
Common maps assemble 18 topics per language: 15 general topics, two commands, and a rights and limitations notice.

With local tools configured, publish into a new subdirectory of `local/`:

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

Publication includes both man pages in each selected language.
It neither regenerates nor modifies Markdown sources.
General guides first pass through `scripts/build_dita_manual.py`; `scripts/manual_sources.py` assembles publication maps.
Commands and notices remain DITA sources edited directly in both languages.
Expected final evidence will be recorded in `docs/publication/validation.json` after checking.
Historical man renderings described below do not prove complete validation of all four formats.

## Edit the DITA source, then generate roff

DITA is an XML format that structures manual topics.
Canonical sources are the four `.dita` files under `fr/` and `en/`.
The [French map](manual-fr.ditamap) and [English map](manual-en.ditamap) each assemble two topics.
Sections, paragraphs, examples, and option descriptions are distinct DITA elements.
The manual is not stored as one roff block inside XML.
Files ending in `.1` are generated: do not edit them directly.

Prerequisite: Python 3.11 or later, from the repository root.
The generator needs no additional dependency, installation, or network connection.

1. Revise French and English DITA topics with the same options and examples.
2. Rebuild all four pages:

   ```sh
   python scripts/build_man_pages.py
   ```

3. Check their agreement without writing:

   ```sh
   python scripts/build_man_pages.py --check
   ```

Expected result: the check exits with status 0 if all four pages exactly match the sources.
Status 1 indicates a missing or different page; status 2 indicates a handled error.
Mode `--check` creates no file, directory, or temporary file.
The generator accepts only the six planned sources and four planned destinations.
It rejects links, junctions, and hard-linked files in their paths.
It stages neighbouring files, then replaces each page separately.
Publication is atomic per file, not across all four pages.
An interruption can leave a partially rebuilt set; rerun generation after checking the sources.

Declarations identify OASIS DITA 1.3 Base Topic and Base Map.
The generator neither downloads nor loads an external DTD.
It rejects custom entities and structures outside its supported profile.
Its structural check does not replace normative validation with local OASIS grammars.
DITA validation and rendering of new pages must be recorded separately.

## Read directly on Linux or WSL

Prerequisite: have `man` and a rendering engine in an existing Linux environment.
WSL lets you use a Linux environment on Windows.
These instructions do not install WSL or another tool.
From Linux or WSL, place the terminal at the root of the local project copy.

1. Open the French main manual:

   ```sh
   man -l docs/man/fr/man1/gnu-astrolist.1
   ```

2. To leave the usual pager, press `q`.
3. Open the English cache manual:

   ```sh
   man -l docs/man/en/man1/gnu-astrolist-cache.1
   ```

Expected result: the reader displays the selected page's sections.
Reading executes no GNU Astrolist command and reads no Seestar drive.
To change language or command, choose another file in the table.
The `-l` option here belongs to `man`, not GNU Astrolist.

## On PowerShell

PowerShell does not supply a Unix `man(1)` reader by default.
Its `man` alias can mean `Get-Help`, which does not render these roff pages.
If WSL and its reader are available, use the WSL terminal as explained above.
Otherwise, read the roff sources in an editor or consult the project's Markdown guides.
Source reading exposes formatting commands, such as `.SH` for a heading.
Do not claim a verified rendering from source reading alone.

## Install pages for your user, without administrator rights

This optional procedure describes a future reader action.
Writing these pages did not execute it in your environment.
It installs manuals, not Python programs.
It does not replace GNU Astrolist installation.

Prerequisite: a Linux shell and a language-aware `man` implementation, such as man-db.
Commands start at the repository root.
Choose personal directories on the computer only, never Seestar storage.
If these destination files already exist, the `cp` commands replace them.

1. Create directories for both languages:

   ```sh
   mkdir -p "$HOME/.local/share/man/man1" "$HOME/.local/share/man/fr/man1"
   ```

2. Copy English pages into the default-language directory:

   ```sh
   cp docs/man/en/man1/gnu-astrolist.1 docs/man/en/man1/gnu-astrolist-cache.1 "$HOME/.local/share/man/man1/"
   ```

3. Copy French pages into the French directory:

   ```sh
   cp docs/man/fr/man1/gnu-astrolist.1 docs/man/fr/man1/gnu-astrolist-cache.1 "$HOME/.local/share/man/fr/man1/"
   ```

4. Read the French page with this explicit search path:

   ```sh
   man -M "$HOME/.local/share/man" -L fr 1 gnu-astrolist
   ```

5. Read the English page with this explicit search path:

   ```sh
   man -M "$HOME/.local/share/man" -L C 1 gnu-astrolist-cache
   ```

Expected result: `man` finds the copied pages without modifying system directories.
Options `-M` and `-L` belong to man-db; availability depends on the installed reader.
If the reader lacks them, use direct reading with `man -l`.
Installation paths in this procedure change no environment variable.

## Checks and limitations

The [man-page test](../../tests/test_man_pages.py) compares documented options with both commands' actual help.
It also checks aliases, parallel examples, and their offline argument parsing.
The [reconstruction test](../../tests/test_build_man_pages.py) checks DITA sources, differences, and file protections.
It applies no deletion, replacement, or download.
Static checking does not replace rendering with `man`, `groff`, or `mandoc`.
Rendering results must be recorded separately by the person performing those checks.

On 3 December 2026, all four pages rebuilt from DITA sources were rendered with `groff` on Ubuntu WSL.
No new installation was needed.
The following command, adapted to each file, produced zero warnings for all four pages:

```sh
groff -Kutf8 -man -Tutf8 -ww docs/man/fr/man1/gnu-astrolist.1
```

`-Kutf8` specifies UTF-8 source encoding; `-Tutf8` selects the output text format.
Without `-Kutf8`, this environment reported source accents.
Those warnings did not demonstrate a defect in the pages.
The local renderings have the following lengths:

| Language | Command | Rendered lines | Warnings |
| --- | --- | ---: | ---: |
| French | `gnu-astrolist` | 379 | 0 |
| French | `gnu-astrolist-cache` | 165 | 0 |
| English | `gnu-astrolist` | 361 | 0 |
| English | `gnu-astrolist-cache` | 151 | 0 |

This evidence concerns these local renderings, not accessibility certification or a beginner trial.

The [bilingual charter](../redaction/README.en.md) guides writing.
These pages do not constitute WCAG, ISO, or ASD-STE100 certification.
A paper or terminal version is not a Word document.
Contrast, navigation, and width depend on the reader and terminal.
No beginner reader trial is attested here.

To learn through illustrated steps, follow the [tutorial for ages 10 and above](../TUTORIEL.en.md).
For an observed problem, consult the [catalogue and failure guide](../CATALOG_UPDATES.en.md).
The format reference is [man(7), Linux man-pages](https://man7.org/linux/man-pages/man7/man.7.html).
