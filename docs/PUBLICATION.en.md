# Publish the manual in four formats

[Version française](PUBLICATION.md)

## Purpose and status of this workflow

Publication starts from the same French and English DITA topics.
DITA structures content; a map assembles topics in reading order.
The command prepares four formats: PDF, HTML5, man pages, and GNU Info.
It uses neither LaTeX nor automatic installation.

This guide describes DOC-PUB publication.
The [record dated 3 December 2026](publication/validation.json) distinguishes the validation team's trials from final generation after content freeze.
Trials produced all four formats in French and English.
PDFs, GNU Info, and man pages were opened during these trials.
Opening HTML5 in a browser must be identified separately in the record, not inferred from link checks.
Final generation retains its own evidence; trial results do not replace it.
Earlier LaTeX validations retain their historical dates and scope.
They do not validate the new workflow.

Manual PDFs are separate from the astronomical PDF reports created by the application.
This documentation change does not replace the observing-report engine.

## Read reference PDFs

- [Complete French manual](manual/fr/GNU-Astrolist-manuel.pdf).
- [Complete English manual](manual/en/GNU-Astrolist-manual.pdf).

These public documentation copies are versioned under `docs/manual/`, after DITA/FOP generation and checks.
They are separate from full outputs and temporary files kept under `local/`.
Reconstruction performs no automatic GitHub publication.
The [reference-copy guide](manual/README.en.md) describes reconstruction, checks, and copying.
Markdown and DITA sources remain canonical; do not edit PDFs directly.
These documents are never personal reports produced by the application.

## Prerequisites

- Use Python 3.11 or newer in the project's development environment.
- Have DITA Open Toolkit, called DITA-OT, with the PDF2 and HTML5 transformations.
- Have Apache FOP to typeset PDF output from PDF2.
- Use Java 17 or newer for this DITA-OT workflow.
- Have GNU Texinfo and `texi2any --info` to produce GNU Info.
- Have the required topics, maps, images, and fonts in the local copy.

PDF2 is DITA-OT's PDF transformation. FOP converts its page-layout description to PDF.
HTML5 is the format of the manual's web pages.
**Man pages** describe commands in the structured roff text format.
**GNU Info** is a manual navigated through nodes and menus.
**Texinfo** is its intermediate source format; Info output does not require LaTeX.

Authorised portable tools stay in `local/` on the computer.
The script neither downloads nor installs them.
Java 8 alone does not meet this workflow's prerequisites.
An executable's presence proves neither compatibility nor successful rendering.

## Configure local tools

Prerequisite: have the authorised portable tools and their local paths.
From the project root:

1. If needed, create the `local` folder.
2. Copy the configuration example:

   ```powershell
   Copy-Item docs/publication/tools.example.json local/manual-tools.json
   ```

3. Adapt paths in `local/manual-tools.json` using the example's fields.
4. Check the specified tools' versions before using them.

The JSON file describes tool configuration. JSON is a structured text format.
Do not invent extra fields: follow the versioned example.
Local configuration must contain neither secrets nor paths to publish in a contribution.
`--tools local/manual-tools.json` explicitly selects this configuration.


### Portable Java and the Windows Texinfo wrapper

`java_home` is optional. An empty string `""` preserves Java selection from the existing environment.
That environment must still provide Java 17 or newer.
To select portable Java, set `java_home` to its local folder.
This selection neither installs Java nor changes the system.

On Windows, the versioned wrapper uses Ubuntu and Perl already present in WSL, the Windows Linux environment.
Texinfo is extracted locally, without system installation.
The wrapper prepares neither Ubuntu nor Perl. Their presence is a prerequisite for this Windows route.

1. Check that Ubuntu and Perl are present in WSL.
2. Locate the Texinfo extraction at `local/publication-tools/texinfo/root`.
3. Configure `texi2any` as a command prefix in `local/manual-tools.json`:

   ```json
   {
     "texi2any": ["python", "scripts/run_texi2any_wsl.py", "--root", "local/publication-tools/texinfo/root"]
   }
   ```

This excerpt shows only the `texi2any` field. Keep the other configuration fields.
The prefix corresponds to this command:

```powershell
python scripts/run_texi2any_wsl.py --root local/publication-tools/texinfo/root
```

Publication forwards the `--info` arguments and required paths to it.
On other systems, use `texi2any` directly, for example with the `["texi2any"]` prefix.
Do not confuse the Windows wrapper with automatic Texinfo installation.

## Maintain canonical sources

A **canonical** source is the reference text to edit, rather than a generated copy.
General guides remain authored in Markdown, in French and English.
`build_dita_manual.py` converts them to DITA topics.
Command DITA topics remain the canonical sources for man pages.
Do not replace these topics with a second independent text.

Maps `docs/publication/manual-fr.ditamap` and `manual-en.ditamap` assemble general guides and commands.
Outputs reuse this content and the versioned illustrations.
Each language assembles 18 topics, including the `NOTICE` topic.
`build_manual_tex.py` remains a compatibility wrapper for the current workflow, without producing LaTeX.
Do not edit generated PDF, HTML, roff, Info, or Texinfo files directly.

If a guide changes, from the project root:

1. Edit its French and English versions.
2. Rebuild the general topics:

   ```powershell
   python scripts/build_dita_manual.py
   ```

3. Rebuild the publication maps:

   ```powershell
   python scripts/build_publication_maps.py
   ```

4. Check sources without running rendering tools:

   ```powershell
   python scripts/publish_manual.py --check-sources
   ```

5. Publish formats with the configured tools, as described below.

If a command changes, edit its two canonical DITA topics before rebuilding affected formats.
Reconstruction must preserve options, examples, units, tables, references, and scientific limits.
Useful images retain alternative text and a textual explanation.
GNU Info must also give access to that explanation without depending on image display.

## Publish both languages

From the root, the common publication command is:

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

All languages are selected by default: French and English.
To select the local configuration explicitly:

```powershell
python scripts/publish_manual.py --output local/manual-publication --tools local/manual-tools.json
```

To produce French only:

```powershell
python scripts/publish_manual.py --output local/manual-publication --tools local/manual-tools.json --language fr
```

To produce English only:

```powershell
python scripts/publish_manual.py --output local/manual-publication --tools local/manual-tools.json --language en
```

Expected result after successful publication: the following files exist for each selected language.
This expectation does not mean publication has already been verified.
`{output}` represents the selected folder. `{lang}` is `fr` or `en`.

| Format | Expected path |
| --- | --- |
| PDF | `{output}/{lang}/pdf/manual-{lang}.pdf` |
| HTML5 | `{output}/{lang}/html5/index.html` |
| man: application | `{output}/{lang}/man/man1/gnu-astrolist.1` |
| man: cache | `{output}/{lang}/man/man1/gnu-astrolist-cache.1` |
| GNU Info | `{output}/{lang}/info/gnu-astrolist-{lang}.info` |
| Intermediate Texinfo | `{output}/{lang}/texinfo/gnu-astrolist-{lang}.texi` |

Texinfo remains an intermediate for GNU Info, not a fifth requested publication format.
Keep full outputs and temporary files under `local/`, never on Seestar storage.
Only the two checked public reference PDFs are then copied under `docs/manual/`.
This explicit copy publishes nothing remotely.
Prefer a fresh output folder when checking complete publication.

## Check sources in continuous integration

CI, or continuous integration, runs automated checks.
The following check does not require DITA-OT, Java, FOP, or Texinfo:

```powershell
python scripts/publish_manual.py --check-sources
```

It checks sources according to the script's validations.
It does not produce the four formats or prove correct rendering.
Keep this check separate from XML validation against official OASIS grammars.
Well-formed XML alone is not evidence of DITA conformance.

## Check the produced files

Prerequisite: have generated outputs and `pypdf` in the development environment.
`pypdf` lets the checker read PDF structure.
This check starts no installation.

From the root, run:

```powershell
python scripts/check_manual_outputs.py --output local/manual-publication
```

The check examines outputs for both languages by default.
It checks PDF links, local HTML5 links, Info nodes and cross-references, and man page structure, among other checks.
Its result does not prove that the manual was opened in a browser or Info reader.
Actual openings performed by the validation team must be recorded separately.

Validation of the **42 XML documents against official grammars** is separate evidence.
This count describes the scope to record; this revision claims no newly executed validation.
Also distinguish `--check-sources`, generation, and accessibility audits.
See the [record dated 3 December 2026](publication/validation.json) for results and limits.

## Check outputs and record evidence

For each language, after generation:

1. Open the PDF to check pages, text, tables, characters, and illustrations.
2. Open the HTML5 entry to check links, navigation, and reading on a narrow screen.
3. Examine both man pages with a suitable reader, if available.
4. Open GNU Info to check the Top node, menus, hierarchy, and cross-references.
5. Compare commands and expected results between languages.
6. Record the date, tool versions, checked outputs, and observed limits.

Do not announce complete publication if a generator or required output is missing.
A static check does not replace opening a format in a reader.
Successful generation proves neither WCAG accessibility, ISO conformance, school reading level, nor scientific validity.
Beginner trials and accessibility audits remain separate checks.
The application retains its current French labels.

See the [charter](redaction/README.en.md), [review checklist](redaction/REVIEW.en.md), and [contribution guide](../CONTRIBUTING.en.md).

## Validate the DITA grammar separately

Prerequisites: the official OASIS DITA 1.3 Base grammars and a Python environment with `lxml`.
The check downloads nothing and runs no publication engine.

```powershell
python scripts/validate_manual_grammar.py --grammar-dir local/dita-1.3-validation/base-grammars/rng/base/rng
```

Expected result: 42 valid files and `"valid": true`.
The [local report](publication/validation.json) records the actual result and grammar provenance.
RELAX NG validation checks an XML grammar. It is not an accessibility audit.

The HTML style sheet keeps resources on the computer and adapts images to narrow screens.
SVG diagram arrows use an orientation compatible with the PDF engine.
GNU Info retains useful text descriptions without depending on images.
