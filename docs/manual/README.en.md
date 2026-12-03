# Read and rebuild reference PDFs

[Version française](README.md)

## Read the complete manual

- **[Complete manual — French PDF](fr/GNU-Astrolist-manuel.pdf)**.
- **[Complete manual — English PDF](en/GNU-Astrolist-manual.pdf)**.

These PDFs are public documentation copies, versioned with the project.
They are never personal observing reports produced by the application.
Markdown and DITA sources are **canonical**: they contain the reference text to edit.
Do not edit a PDF directly.
Copies come from DITA/FOP, without LaTeX.
Earlier validations retain their historical dates and scope.

## Rebuild the copies

Prerequisite: have current sources and local tools configured according to the [publication guide](../PUBLICATION.en.md).
The `local/manual-reference-build` folder must be fresh and must not exist before reconstruction.
From the project root on the computer:

1. Rebuild all four formats in both languages:

   ```powershell
   python scripts/publish_manual.py --output local/manual-reference-build
   ```

2. Check outputs:

   ```powershell
   python scripts/check_manual_outputs.py --output local/manual-reference-build
   ```

3. Open the French PDF to check its content and metadata.
4. Open the English PDF to perform the same check.
5. Check that PDFs contain no personal data or private paths.
6. After checks succeed, copy the French PDF:

   ```powershell
   Copy-Item local/manual-reference-build/fr/pdf/manual-fr.pdf docs/manual/fr/GNU-Astrolist-manuel.pdf
   ```

7. Copy the English PDF:

   ```powershell
   Copy-Item local/manual-reference-build/en/pdf/manual-en.pdf docs/manual/en/GNU-Astrolist-manual.pdf
   ```

8. Record the copies' hashes in `docs/manual/manifest.json`.

Folders `docs/manual/fr` and `docs/manual/en` must exist before copying.
The `Copy-Item` commands replace existing reference copies; they must never target a personal report.
Expected result: both reference PDFs match the generated and checked files.
The [manifest](manifest.json) identifies copies through SHA-256 hashes, content fingerprints used to check integrity.
A hash is neither an author's cryptographic signature nor scientific certification.
Update the manifest after each PDF replacement.

## Distinguish public copies from local reconstruction

Full outputs stay under `local/manual-reference-build`: PDF, HTML5, man, Info, and Texinfo intermediates.
Only the two checked public PDF copies are intended for `docs/manual/`.
Reconstruction and copying create no commit, push, or GitHub publication.
Any remote publication requires separate authorisation.
Tools, caches, and personal reports stay local, outside read-only Seestar archives.
File checks replace neither accessibility audits nor beginner trials.

See the [publication record](../publication/validation.json) and [main README](../../README.en.md).
