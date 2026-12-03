# 0009 — Publish four formats from a shared DITA map

[Version française](0009-publication-dita.md)

- Date: 2026-12-03
- Status: decision adopted for local publication; final evidence recorded separately.
- Plan: DOC-PUB, `ba4f2ba`.

## Context

The manual must be available as PDF, HTML5, `man` pages, and GNU Info.
A `man` page is read through the system's command manual.
GNU Info presents a navigable document through a compatible reader.
Maintaining four independent texts would create differences between formats and languages.
The publication pipeline must preserve sources and work with tools already prepared.
LaTeX is not part of this pipeline.

Markdown guides remain the editorial sources for general topics.
Their DITA conversion does not transfer editing to generated files.
Command topics and publication notices, however, are edited directly in DITA.
Both origins must feed the same document assembly.

## Decision

Use one publication map per language:

- `docs/publication/manual-fr.ditamap`;
- `docs/publication/manual-en.ditamap`.

Each map assembles 18 topics: 15 general topics, two commands, and one `NOTICE` topic.
General topics come from French and English Markdown, rebuilt by `scripts/build_dita_manual.py`.
Command topics and the notice remain direct DITA sources.
Do not edit generated DITA copies to correct a Markdown guide.

All four renderers use this same assembly:

| Format | Selected pipeline |
| --- | --- |
| PDF | DITA-OT 4.4.2, PDF2 transformation, then Apache FOP 2.11 |
| HTML5 | DITA-OT 4.4.2, HTML5 transformation |
| `man` | Internal rendering from canonical DITA topics into roff format |
| GNU Info | DITA-to-Texinfo conversion, then compilation with GNU Texinfo 7.1 |

Texinfo is an intermediate documentation format; it does not mean that LaTeX is used.
Internal `man` rendering avoids maintaining a second editorial source in roff.
Conversion conventions and the limits of each format remain documented.

## Shared entry point and source preservation

From the project root, use:

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

The output directory must be new and stay under `local/`.
A later run requires another local output directory.
Publication prepares a snapshot: a working copy of the inputs required by the tools.
Generators work on this snapshot without rewriting editorial sources.
Hashes allow input preservation to be checked.
Logs and the `publication.json` report remain in the local output.

A non-zero exit code signals an incomplete publication.
Success in a single format is insufficient to declare the publication complete.
The report distinguishes results for each format and language.
No tools are installed automatically and no USB or Seestar storage is accessed.
Portable tools retain their licences and notices.
Their public provenance is described in [TOOLS.json](../../publication/TOOLS.json).

## Compatibility and separation of responsibilities

Keep `scripts/build_manual_tex.py` only as a compatible former name for the entry point.
This wrapper calls DITA publication; it does not restore a LaTeX pipeline.
Acceptance requires checking the resulting PDF; the name alone is not evidence of compatibility.

Manual publication remains separate from the application's astronomical reports.
PDF reports using ReportLab are not changed by this decision.
Documentation artefacts, metadata, and licences can change without changing the current version `0.11.0`.
This decision prepares neither a tag nor a new software release.

## Consequences and required checks

The shared map reduces divergence between formats without guaranteeing identical rendering.
Each pipeline requires its own content, link, and rendering checks.
Valid DITA grammar guarantees neither readability nor accessibility in all four formats.
The bilingual [writing charter](../../redaction/README.en.md) remains mandatory.
Examples, units, and expected results must remain consistent in both languages.
Beginner trials and accessibility checks remain separate from compilation.

Check output refusals, partial failures, snapshots, and input preservation with synthetic data.
Inspect PDFs and HTML paths, then check `man` pages and Info navigation.
Record tool versions, results, and the limits of each check.
This decision claims no final success before these checks run.

See the [publication guide](../../PUBLICATION.en.md) for commands, prerequisites, reports, and limits.
