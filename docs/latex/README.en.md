# Build the manual PDFs with LaTeX

[Version française](README.md)

The PDF manual uses the French and English DITA maps.
Each language contains fifteen guides and two command references, giving seventeen chapters.
The exporter follows the maps: its code fixes no chapter count.
DITA structures XML topics. LaTeX lays out pages; XeLaTeX produces PDFs.
Texts remain in editorial sources and DITA topics.
Do not edit the generated `manuel-fr.tex` and `manuel-en.tex` files directly.

## Tools already available

Prerequisites: Python 3.11 or later and current DITA topics.
Compilation requires XeLaTeX, fontspec, geometry, hyperref, graphicx, array, and longtable.
TeX Live 2026 supplies these tools on the preparation computer.
The Python generator starts no installation or network connection.
Regular and bold DejaVu Sans fonts come from `src/gnu_astrolist/data/fonts/`.
Their [original licence](../../src/gnu_astrolist/data/fonts/LICENSE_DEJAVU.txt) still applies.
Code also uses these fonts to preserve scientific characters.
This code font does not guarantee equal width for every character.

## Generate TeX sources

From the project root:

1. Rebuild topics using the [DITA guide](../dita/README.en.md).
2. Rebuild references using the [command guide](../man/README.en.md).
3. If SVG files changed, run `node scripts/build_manual_images.cjs`.
4. Run `python -B scripts/build_manual_tex.py`.
5. Run `python -B scripts/build_manual_tex.py --check`.

Expected result: both TeX files and `manifest.json` match current sources.
`--check` reads sources and compares expected results without writing.
It rejects drift in texts, images, or hashes.
It rejects symbolic links, junctions, and files with hard links in paths used.
Outputs are fixed under `docs/latex/`. No USB path or other arbitrary output is accepted.

Versioned PNG files allow compilation without Node or Sharp.
Their optional reconstruction needs Node and Sharp already available in the tool environment.
No automatic installation is provided.
Images come from project SVG files. `assets/sources.json` retains sources and their SHA-256 hashes.
A hash identifies file content and helps detect changes.
SVG hashes use the LF line endings required by the repository.
PNG conversion preserves synthetic diagrams; it creates no photographs or screenshots.
Alternative text is printed beside figures. Source explanations remain present.

## Compile PDFs locally

Prerequisites: XeLaTeX in PATH and generated sources.
Run these PowerShell commands from the project root:

1. Create output folders:

   ```powershell
   New-Item -ItemType Directory -Force local/manual-pdf/fr,local/manual-pdf/en
   ```

2. Retain the absolute local folder path:

   ```powershell
   $manualPdfRoot = (Resolve-Path local/manual-pdf).Path
   ```

3. Open the TeX source folder:

   ```powershell
   Push-Location docs/latex
   ```

4. Compile French twice to resolve the contents and links:

   ```powershell
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/fr" manuel-fr.tex
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/fr" manuel-fr.tex
   ```

5. Compile English twice:

   ```powershell
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/en" manuel-en.tex
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/en" manuel-en.tex
   ```

6. Return to the project folder:

   ```powershell
   Pop-Location
   ```

Expected result: `local/manual-pdf/fr/manuel-fr.pdf` and `local/manual-pdf/en/manuel-en.pdf`.
PDFs, logs, and temporary files remain under `local/`, outside Seestar archives.
A successful compilation does not prove every page is readable.
Inspect all pages, tables, commands, links, and scientific characters.
If the log requests another pass, repeat the corresponding compilation.

## Traceability and limits

The manifest retains version, maps, topics, DITA metadata, fonts, and input/output hashes.
Hashes stay outside chapter text; a link gives access to each topic's source.
TeX sources contain neither an implicit current date nor a personal path.
The edition date comes from command-reference metadata.
Texts, lists, simple tables, images, and links become LaTeX structures.
Unsupported XML structures cause explicit rejection.
Examples are escaped and never become executable LaTeX commands.
Links to documents outside the current volume use the public GitHub repository.
The generator does not contact those destinations.

Publishing several files is atomic per file, not across the entire manual.
After interruption, rebuild and check sources before compilation.
Reproducibility targets TeX sources and the manifest, not binary-identical PDFs across engines.
Layout targets A4, 12-point body text, comfortable margins, black headings, numbered pages, and clickable contents.
Text is left-aligned. Displayed paths can wrap after a slash without changing link addresses.
The contents reserve wider columns for numbers such as `11.20` and three-digit page numbers.
It proves no WCAG, PDF/UA, ISO, or STE conformance.
Beginner trials, reading order, and PDF accessibility need their own recorded checks.
The [local PDF report](validation.json) records sources, hashes, and checks from 3 December 2026.
