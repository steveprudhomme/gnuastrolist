# Check for Seestar acquisitions

[Version française](SEESTAR.md)

An **acquisition** is an image file recorded during an observing session.
`--seestar-path FOLDER` adds archive checks to terminal, TXT, and PDF reports without filtering the observing list.
The path points to the MyWorks folder, for example `E:\MyWorks`. It can change each time.
Without this option, no Seestar check occurs. Reports retain their previous columns.

## Read-only access

The scanner reads folder and file names and metadata only.
**Metadata** describes a file, such as its size, without reading its image content.
It does not open images or FITS files. FITS is a scientific image format.
It creates no cache and never renames, moves, deletes, or changes source files or their attributes.
It runs no program found in the archives.
The `.git`, `.cache`, and `__pycache__` folders are ignored.
Symbolic links and junctions, which redirect filesystem paths, are not followed.
Their presence conservatively makes the inventory incomplete.

TXT/PDF destinations are resolved before processing and checked again before writing.
Export below the source root is rejected, including through a link or relative path.
If the Windows source volume differs from the software's volume, the whole source volume is protected against exports.
Existing output files with multiple hard links are rejected. Hard links give several names to the same file.
The PDF API also applies this protection before creating its temporary file.

Since ECC-A, `--overwrite` allows deliberate replacement of an existing ordinary report.
It never allows replacement of an acquisition in protected archives.
Inputs, cache, and software resources also remain protected.
Links/junctions in an export destination are rejected even outside archives.
TXT now uses the same atomic per-file preparation as PDF; see the [export guide](EXPORTS.en.md).
Atomic publication makes one completed file available in a single filesystem operation.
The two exports remain independent.

This is an application policy. The software does not remount the disk read-only or change its permissions.
Shell output redirection is outside this protection. Do not redirect terminal output to the source disk.
Store reports in `local/` on the project disk, never in the archives.

## Recognition rules

The scanner recognises Seestar acquisition names starting with `Stacked_` or `Light_`.
These prefixes must be followed by a target name and an exposure such as `_10.0s_`.
An image count can follow the prefix. **Synthetic** examples:

```text
MyWorks/M 31/Stacked_20_M 31_10.0s_LP_20260815-210000.fit
MyWorks/NGC 869-sub/Light_NGC 869_10.0s_LP_20260815-210000.fit
```

Accepted extensions are `.fit`, `.fits`, `.fts`, `.jpg`, `.jpeg`, `.png`, `.tif`, and `.tiff`, regardless of letter case.
Empty files and thumbnails ending in `_thn`, `_thumb`, or `_thumbnail` are excluded.
A folder bearing an object's name is insufficient without a recognised acquisition.

M, NGC, IC, and C identifiers are normalised for spaces, leading zeros, and letter case.
Component suffixes are preserved.
The chosen name, catalogue designation, and displayed aliases are used. An **alias** is another name for the same entry.
Explicit Messier/Caldwell mappings in bundled data are available even in single-catalogue mode.
An `M 31` acquisition can therefore be found for NGC224.

There is no matching by angular proximity, interpretation of common names, or reading of the FITS `OBJECT` header.
A differently named file can be ignored.
Groups and components remain distinct: an NGC869 image does not prove acquisition of the whole C14 group.
For GCVS, only the explicit catalogue name is matched. Other designations are not inferred.

## Meaning of statuses

The interface currently uses French labels. The table explains their meaning without changing them.

| Status shown | Meaning |
| --- | --- |
| Fait (empilé) | At least one recognised, non-empty `Stacked_` file matches the target. |
| Brutes seules | At least one recognised `Light_` file exists; a complete scan found no stack. |
| Brutes (incomplet) | Raw frames were found, but a stack could exist in an unreadable part. |
| Non trouvé | No recognised acquisition matched after a complete scan. |
| Indéterminé | No evidence was found and the scan was incomplete, for example because access was denied. |

A **stack** combines several exposures. **Raw frames** are individual exposures before that combination.
The summary gives the consulted root and incident count without publishing the file list.
Positive evidence remains positive if another folder is unreadable.
A missing root, a file instead of a folder, or a linked root gives an explicit error before report processing.

`Fait` means a recognised archive exists. It does not establish scientific validity, integration time, framing, content, or quality.
`Non trouvé` does not mean “never photographed”.

## HYG stellar designations

For Bayer/Flamsteed, Greek letters, HYG abbreviations, and spelled-out names are explicitly matched: `α Lyr`, `Alp Lyr`, `alpha Lyr`.
Component indices are preserved.
The Flamsteed number, exact common name, and HYG key can also identify an entry.
Common names are not extended through resemblance or position.

A name shared by several HYG entries is not evidence for each entry.
Without other unique evidence, a file with that name produces **Indéterminé (nom partagé)** (“undetermined: shared name”).
An explicit identifier such as `HYG 36744` can resolve the ambiguity.
Other catalogues retain their previous naming rules.

## Checking and privacy

Artificial objects use an explicit `NORAD25544` / `SATCAT25544` number or the full COSPAR designation `1998-067A`.
A bare number or common name shared by several pieces is not evidence.
CelesTrak cache checks and state files remain outside the protected source root.

Comets use their full designations: `161P`, `C/2023 A3`, `73P-B`.
Filename forms such as `C_2023_A3` are explicitly normalised.
A shared name such as ATLAS alone is not an identity. A fragment is not treated as its parent.
Catalogue update caches receive the same boundary protections before writing when a Seestar root is supplied.

For asteroids, prefer an explicit name such as `MPC4`.
The exact source name (`Vesta`), `4 Vesta`, or `(4) Vesta` is also recognised.
`M4`, `C4`, and the bare number `4` are never treated as Vesta.
A recognised acquisition does not mean that the asteroid still occupies the same field today.
All source-disk protections also apply to these objects.

Ordinary tests use synthetic archives in temporary test directories.
They do not use the user's Seestar disk.
The authorised real manual trial kept reports only in `local/`, which Git ignores.
Archive presence and paths can be personal information. Do not attach them automatically to public contributions.
