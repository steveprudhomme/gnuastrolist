# Contributing to GNU Astrolist

[Version française](CONTRIBUTING.md)

Approved batches **ECC-A to ECC-I** use ECC.
Keep their identifiers in plans, changes, and reports.
Read the [ECC method](docs/DEVELOPPEMENT_ECC.en.md).
Select the first incomplete batch in ROADMAP.md.
A next-step response must explicitly mention ECC use; that request alone does not trigger implementation.

Thank you for contributing to GNU Astrolist.

The current instruction limits work to local copies.
Document each batch in the tutorial with versioned explanatory images.
The GitHub operations below describe the future contribution process.
They remain deferred while the local-only instruction applies.
An explicit publication instruction can authorise a specific branch, such as the independent ECC-D to ECC-I batch.
It does not authorise merging.

Documentation must now be bilingual, in French and English.
Apply the [writing charter](docs/redaction/README.en.md) to new and revised texts.
Update both languages in the same change.
Python identifiers, commands, and options stay unchanged, in English.
The current interface remains French; this policy does not deliver an English interface.
Aim for 20 words per procedural sentence and 25 per explanatory sentence.
Define technical terms and use exact interface labels.
Write for the start of secondary school; the tutorial keeps its path for readers aged 10 and above.
Code, documentation, translation, and scientific validation contributions are welcome.
The cycle is **Goal / Produce / Submit / Wait / Repeat**.
It means: define a verifiable result, produce a focused change, submit it, allow review time, then revise from feedback.

1. Create a short-lived branch from `main`.
2. Install an isolated environment with the [appropriate lock file](requirements/README.en.md).
3. Add or adapt tests.
4. Add a [change fragment](changes/README.en.md) with type `bug`, `improvement`, or `feature`.
5. If the change breaks compatibility, set `breaking = true`.
6. Run `pytest`.
7. Run `ruff check .`.
8. Run `python -B scripts/versioning.py check`.
9. Run `python -B scripts/versioning.py preview`.
10. If publication is authorised, submit a pull request describing the problem, solution, and remaining limitations.

Expected result: checks pass and the proposal enables review of the change.
A pull request, or PR, proposes a change for review before merging.

Before future batches, describe the plan in ROADMAP.md and save it in a local commit before coding.
Maintain relevant Markdown files, including the tutorial, changelog, and data notices.
Use short-lived branches and the supplied pull request template.

Original contributions use GPL-3.0-or-later, without a blanket transfer of rights.
Read the [DCO explanation](DCO.en.md) before adding your own attestation with `git commit -s`.
Do not attest on someone else's behalf.
Preserve licence notices and add an SPDX header to new Python files.

Detailed installation is in [INSTALL.en.md](INSTALL.en.md).
Also run `python scripts/check_repository.py`.
For a release, run `python -m build`, then `python scripts/check_distribution.py`.
Routine tests stay offline; simulate service responses.
Public examples use only public or synthetic data.
Follow [PRIVACY.en.md](PRIVACY.en.md) and [SECURITY.en.md](SECURITY.en.md).

A scientific method change requires references and comparison cases.
An architecture change requires a documented decision.
See [GOVERNANCE.en.md](GOVERNANCE.en.md) and [validation](docs/VALIDATION.en.md).

The [SemVer process](docs/VERSIONNAGE.en.md) calculates the next release from fragments.
An issue without a fix does not prepare a version.
The number, tag, and Release do not change automatically for each PR.

Code must remain readable on Python 3.11 and later.
New astronomical data need documented provenance, version, and redistribution conditions.
Never invent a celestial result to satisfy an example or test.

Additional checks: [ECC-E quality](docs/QUALITE.en.md), [observed GitHub status](docs/GOUVERNANCE_VERIFIEE.en.md), and [releases](docs/RELEASE.en.md).

## Documentation review

SPDX is a standard licence identifier.
SemVer distinguishes major, minor, and patch versions.
A lock file fixes dependency versions used in an environment.
Provide alternative text and a textual explanation for useful diagrams.
Identify synthetic examples; do not fabricate screenshots.
Check both languages with the same examples, units, and expected results.
Record missing beginner trials and accessibility checks.
Do not claim unverified conformance.
