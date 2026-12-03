# Rebuild the DITA manual offline

[Version française](README.md)

## Purpose of this export

French and English Markdown files remain the canonical sources.
The script produces a structured XML manual using DITA 1.3 Base Edition.
One generic `topic` corresponds to each source document.
One `map` assembles the topics for each language.
Do not correct generated files by hand.

## Prepare the environment

Use the project's locked development environment.
It contains the `markdown-it-py` parser, used without network access.
The manifest records its version to make reconstruction verifiable.
The script installs no packages and downloads no grammar.
Installation instructions are in [INSTALL.en.md](../../INSTALL.en.md).

## Rebuild the files

From the project root:

1. Edit the French and English Markdown sources in the same change.
2. Run the following command.

```powershell
python -B scripts/build_dita_manual.py
```

Expected result: `DITA: 30 topics rebuilt`.
The script writes only the planned outputs under `docs/dita`.
It keeps images and other resources at their source locations.
It references them through relative paths; moving only the XML files breaks those links.

## Check without rewriting

1. Run the following command.

```powershell
python -B scripts/build_dita_manual.py --check
```

Expected result: `DITA: 30 topics checked`.
The `--check` mode creates no directories, temporary files, or output.
Python's `-B` option also prevents Python module caches.
A missing, modified, or outdated file causes failure.
Known UTF-8 text is canonicalised to LF line endings before hashing.
This covers `.md`, `.svg`, `.json`, `.py`, `.txt`, and the `LICENSE` file.
LF and CRLF copies therefore produce the same export without rewriting sources.
Whitespace other than line endings remains significant.
Binary files keep their exact bytes and hashes.
The script checks identifiers, local links, and map references.
It does not visit external websites.

## Generated files

- `manual-fr.ditamap` and `manual-en.ditamap`: maps for both languages.
- `fr/*.dita` and `en/*.dita`: 15 topics per language.
- `manifest.json`: sources, hashes, identifiers, outputs, and parser version.

Topics have the names README, INSTALL, TUTORIEL, PARAMETRES,
SATELLITES, SEESTAR, ASTEROIDS, COMETS, CATALOG_UPDATES, CACHE,
METEO, EXPORTS, ARCHITECTURE, DEPANNAGE, and GUIDE_UTILISATEUR, followed by `.dita`.
The `xml:lang` attributes are `fr-CA` and `en`.

The maps offer learning, doing a task, checking a detail,
understanding, and troubleshooting by symptom.
The `outputclass` attributes identify these Diátaxis needs.
They are not DITA `task`, `concept`, or `reference` specialisations.
The README remains an introduction in the explanation group.
The detailed user guide belongs to the reference group.

## Checks and limits

The script rejects symbolic links, junctions, and files with hard links.
It rejects local paths outside the project and special files.
Unsupported Markdown content causes failure without silent omission.
Paragraphs, lists, tables, images, links, and commands become structured XML elements.
Secondary headings become flat sections; `outputclass` retains their level.
Commands become `pre` elements; their content is preserved.
Inline code and emphasis become `ph` elements identified by `outputclass`.
Raw HTML, block quotations, and thematic breaks are rejected.
Additional link and image titles are also rejected.
Tables with uneven rows are rejected before any cell is lost.

Each file is replaced after local temporary preparation.
The entire reconstruction is not an atomic transaction.
After interruption, run reconstruction again, then `--check`.
Sources remain intact; no real Seestar storage is used.

The internal XML check does not validate the official grammar.
Grammar validation uses local OASIS RELAX NG schemas without network access.
Its scope includes 30 general topics and their two maps.
The four command topics and two maps produced separately bring this total to 38 XML files.
Results are recorded in the [validation record dated 3 December 2026](validation.json).
This record is the evidence for the files checked and results obtained.
It is not a declaration of overall project conformance.
The lxml DTD attempt reached its entity amplification limit in the complex grammar.
This validator refusal is neither successful DTD validation nor a demonstrated XML defect.
Declarations target `basetopic.dtd` and `basemap.dtd` with their DITA 1.3 Base public identifiers.
See [the DITA policy and its limits](../redaction/DITA.en.md).
Well-formed XML proves neither complete conformance, accessibility, nor a successful beginner trial.
