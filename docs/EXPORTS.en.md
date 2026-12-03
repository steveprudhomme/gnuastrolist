# TXT and PDF reports: protect files — ECC-A

[Version française](EXPORTS.md)

The program displays its report in the terminal, the window where you enter commands.
`--output-txt` saves a UTF-8 text copy. `--output-pdf` creates a formatted PDF.
The destination folder must already exist. The two files must have different paths.

## Create a new report

Prerequisite: open the project folder on the computer, outside the Seestar storage.

1. If needed, create `local`:

   ```powershell
   New-Item -ItemType Directory -Force local
   ```

2. Run this example:

   ```powershell
   gnu-astrolist --date 2026-08-15 --time-range 21:00-22:00 --lat 45 --lon 0 --az-min 0 --az-max 360 --min-altitude 20 --objects messier --max-magnitude -20 --offline --output-txt local/soiree.txt --output-pdf local/soiree.pdf
   ```

Expected result: this example deliberately produces an empty list because of `--max-magnitude -20`.
The reports still contain their summaries when the list is empty.
For a real observing list, remove or change this filter. Replace the example date.

## Deliberately replace an older report

By default, an existing file is rejected before updates, weather requests, and calculations.
To keep the older file, choose a different name.
To allow replacement, add `--overwrite` to the command.
This option applies to both requested outputs. Check both names before using it.
It never allows the collisions or protected destinations listed below.

The program does not inspect file content to recognise an “older report”.
With `--overwrite`, any ordinary output file allowed by these checks can be replaced.
Do not select another personal document as an output.

## Destinations that are always rejected

- The same file for TXT and PDF, even through two different paths.
- An output matching a declared input: `--catalog-config`, `--asteroids-file`, `--comets-file`, `--cbat-file`, `--satellite-elements-file`, `--satcat-file`, or `--unoosa-file`.
- Files in the software package and the command's cache folder, which stores downloaded copies.
- Symbolic links, junctions, or other reparse points in an output path. These filesystem features can redirect a path.
- Files with multiple hard links, which give several names to one file, and special files.
- Protected Seestar archives when `--seestar-path` is supplied: the source root and, on a separate Windows volume, that whole volume.

Collision checks use resolved paths and file identities.
Rejections appear as command errors. No report is written for a collision detected before processing.
Active resources and caches remain inputs, not export destinations.

## Atomic writing of each report

An **atomic** publication makes one completed file available in a single filesystem operation.
TXT and PDF are each prepared in a temporary file beside their destination.
After writing finishes, the destination is checked again before publication.
If writing or publication fails, the affected older file remains intact.
The temporary file is removed when the system allows this.

Without `--overwrite`, publication also rejects a file that appeared after the initial check.
Windows uses a rename operation without replacement.
POSIX systems create a hard link, then remove the temporary name.
If the filesystem cannot perform this operation, export fails. It does not fall back to destructive writing.

**The two exports are not one shared transaction.**
TXT can succeed before PDF fails. The completed TXT then remains available.
Atomicity does not promise recovery from hardware failure or abrupt process termination.
A temporary file can remain after such termination.

These checks do not provide hardware protection against malicious path changes during operations.
The real Seestar disk is never used for tests and must remain read-only.

## Python API

An **API** is the interface other Python code uses to call these functions.
`report_files.validate_report_paths()` checks inputs, outputs, Seestar root, cache, and resources without writing.
`report_files.staged_report()` provides the temporary file and publishes the report under the same policy.
The PDF API accepts `overwrite=False`, `input_paths=()`, and `protected_roots=()`.
Direct callers must supply their inputs and Seestar root through the inventory.
The command-line interface supplies its complete context automatically.
