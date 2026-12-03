# Versioning by change type

[Version française](VERSIONNAGE.md)

The owner selected **SemVer**, semantic versioning, on 17 November 2026.
The number is written `MAJOR.MINOR.PATCH`.
The project remains a prototype while it is `0.x`.
The rules below provide no scientific or hardware guarantee.

| Delivered change | Fragment type | Effect from 0.11.0 |
| --- | --- | --- |
| Bug fix | `bug` | 0.11.1 |
| Compatible improvement | `improvement` | 0.12.0 |
| Compatible new feature | `feature` | 0.12.0 |
| Compatibility break, regardless of type | `breaking = true` | 1.0.0 |

A release takes the highest level among pending changes.
Lower components reset to zero.
The three categories remain distinct in the notes, even though improvements and features affect the number in the same way.
Opening an issue alone does not increase a version.

## Declare a change

In a source copy, add a unique file under `changes/` with the code and its tests:

```toml
type = "feature"
summary = "Ajouter une option utile à la préparation d'une soirée."
breaking = false
```

This example keeps the same public French summary: adding a useful option for session preparation.
A fragment is a short change record in TOML, a structured text format.
Its name uses lowercase letters, digits, hyphens, dots, or underscores and ends with `.toml`.
The summary is public and forms one non-empty paragraph.
Unknown keys and invalid types are rejected.
See the [change fragment guide](../changes/README.en.md).

Continuous integration (CI) requires an added or modified pending fragment for code changes in `src/` or `scripts/`.
It also requires one for dependencies/policy in `pyproject.toml` or `versioning.toml`, and for workflows.
A documentation-only change need not prepare a release.
If it must appear in a release, add a fragment.

## Check and preview the next number

Run these commands from the source root with Python 3.11 or later.
They need no additional dependency:

```powershell
python -B scripts/versioning.py check
python -B scripts/versioning.py preview
```

`preview` produces JSON containing the current version, next version, and changes.
Reading modes modify no project file. `-B` also prevents normal Python cache creation.
With the initial ALTMAX and VERSION fragments, the preview is **0.12.0**, while the current version remains **0.11.0**.

## Explicitly prepare a release

1. Have features and fragments validated through normal pull requests, or PRs.
2. Start from a clean copy on a dedicated release branch.
3. Examine the dated preparation without applying it:

   ```powershell
   python -B scripts/versioning.py prepare --date 2026-11-17
   ```

4. On maintainer instruction, replace the example date with the release date.
5. Request application using that date:

   ```powershell
   python -B scripts/versioning.py prepare --date 2026-11-17 --apply
   ```

6. Review the diff, which lists file changes.
7. Commit the preparation.
8. Open the release PR.
9. Wait for review and passing checks.
10. After merging and validating the final commit, follow [release instructions](RELEASE.en.md) for the tag and GitHub Release.

The maintainer creates the tag and Release only on explicit instruction.
The tool creates no tag, signature, push, or Release.
It synchronizes `pyproject.toml`, `__version__`, and `CHANGELOG.md`.
It retains existing notes, opens a new **Non publié** section, and marks processed fragments with `released_in`.
CI reconstructs the plan in memory from its Git base.
It checks the number and prepared files, then rejects additional code in this PR.

This first mechanism does not automate prereleases or development suffixes.
Only canonical `X.Y.Z` releases are accepted.
Moving to a major version remains a compatibility decision.

## Protections and limits

The working path is the script's source location.
No Seestar path or report file is accepted.
Preparation rejects dirty Git copies and inputs containing symbolic links, junctions, or hard links.
It rejects inconsistent versions, invalid dates, and input changes since planning before replacement.
Files are prepared as neighbouring temporary files.

Replacement is atomic **per file**, not for the whole release.
A handled error restores previous files.
If restoration is interrupted or impossible, remaining original copies are retained and the process fails.
An abrupt stop can leave partial preparation.
In that case, retain copies before continuing.
Examine the diff, then restore consistency.
Version checks certify neither signing keys, main protection, nor scientific validity.
