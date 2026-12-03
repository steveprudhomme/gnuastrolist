# PDF fonts

[Version française](FONT_SOURCE.md)

A font defines how characters appear. A glyph is the drawing of a character.
SHA-256 is a fingerprint used to check a file's contents.

The files `fonts/DejaVuSans.ttf` and `fonts/DejaVuSans-Bold.ttf` are copied unchanged from the local Matplotlib 3.10.8 installation.
Their source directory is `matplotlib/mpl-data/fonts/ttf/`.
Matplotlib is not added as a runtime dependency.

These fonts cover the Greek letters and indices used in Bayer names.
PDF generation embeds them and reads them as binary package resources.
It creates no temporary font file on Seestar storage.

Bitstream rights, DejaVu modifications, and Arev glyphs are preserved in the complete notice [LICENSE_DEJAVU.txt](fonts/LICENSE_DEJAVU.txt).
That notice is redistributed with both fonts. These files are not relicensed under GPL.

| File | SHA-256 fingerprint |
| --- | --- |
| DejaVuSans.ttf | `3fdf69cabf06049ea70a00b5919340e2ce1e6d02b0cc3c4b44fb6801bd1e0d22` |
| DejaVuSans-Bold.ttf | `b184b89e3c1075f22f6b71575b6fc20d4972b3cfd3b23322ca6fd596dcaef167` |

The previous Vera font did not correctly cover Greek names in test PDFs.
Tests now require those names to survive text extraction.
