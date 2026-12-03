# Former LaTeX manual: historical documentation

[Version française](README.md)

## Read or rebuild the current manual

Follow the [DITA publication guide](../PUBLICATION.en.md).
Current publication produces PDF, HTML5, man pages, and GNU Info without LaTeX.
The former TeX files and their converted images were removed after inspection of the new French and English PDFs.

The name `scripts/build_manual_tex.py` remains a compatibility entry point for `scripts/publish_manual.py`.
Its former `--check` option becomes `--check-sources`.
This entry point calls no LaTeX tool.

## Historical evidence to retain

The [report dated 3 December 2026](validation.json) describes the former PDFs produced with XeLaTeX / TeX Live 2026.
It preserves their fingerprints, page counts, checks, and limits.
It describes neither the new PDF2/FOP files nor a validation of their accessibility.
Its historical TeX paths identify removed files; they remain part of the traceability record.
For current evidence and its limits, consult the DITA publication guide.
