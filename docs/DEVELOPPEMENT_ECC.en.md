# Develop approved batches with ECC

[Version française](DEVELOPPEMENT_ECC.md)

On 17 November 2026, the owner approved the nine suggestions from the development audit of commit `db2f48b`.
He then requested the ECC prefix to find them during later steps.
A batch is a planned group of related changes.
The detailed plan is in [ROADMAP.md](../ROADMAP.en.md); persistent rules are in [AGENTS.md](../AGENTS.en.md).

## Find the next step

1. Read the roadmap checkboxes in **ECC-A to ECC-I** order.
2. Choose the first batch with criteria still requiring verification.
3. Announce: **“Utiliser ECC pour réaliser ECC-X — objectif du lot.”**
4. If work has started, name its first incomplete substep, such as **ECC-A.1**, without repeating completed work.

The required French announcement means “Use ECC to carry out ECC-X — batch objective.”
ECC-A was merged into `main` through [PR #9](https://github.com/steveprudhomme/gnuastrolist/pull/9), commit `1d75522`.
ECC-B was merged through [PR #10](https://github.com/steveprudhomme/gnuastrolist/pull/10) (`7f3b4d0`).
ECC-C followed through [PR #11](https://github.com/steveprudhomme/gnuastrolist/pull/11) (`b75f5d7`).
ECC-D to ECC-I were implemented in PR #12, rebased onto main.
A PR, or pull request, proposes changes for review. Rebasing places changes on another base commit.
The owner explicitly authorised the merge sequence #10 → #11 → #12, with new checks before each integration.
Checkboxes and evidence are in ROADMAP.md. Do not recommend a completed ECC batch again.
A request for information about the next step does not trigger implementation.

## Batch scope

| Identifier | Objective | Priority |
| --- | --- | --- |
| ECC-A | Protect inputs and make exports reliable | High |
| ECC-B | Make weather data and dew-risk assessment reliable | High |
| ECC-C | Validate parameters before command side effects | High |
| ECC-D | Reproduce environments and distributions | High |
| ECC-E | Strengthen automated quality checks | Medium |
| ECC-F | Coordinate caches and retention | Medium |
| ECC-G | Separate orchestration, report, and astronomical context | Medium |
| ECC-H | Extend scientific validation and performance measurements | Medium |
| ECC-I | Reconcile documentation and open-source practices | Medium |

Substeps always retain the ECC prefix: `ECC-A.1`, `ECC-A.2`, and so on.
Keep these identifiers in plans, commits, and reports.
A commit records a local set of changes. A cache stores reusable copies; retention controls which old copies remain.

## Use ECC to implement a batch

Read available ECC methods relevant to the requested work:

- `python-testing` for deterministic regression tests, which detect a return of earlier defects;
- `python-patterns` for readability, responsibilities, and Python typing;
- `security-review` for inputs, files, and external services;
- `verification-loop` for checks and final review.

Adapt these methods to Python, Windows, and repository constraints.
JavaScript or Linux recipes are not commands to execute unchanged.
Do not claim to use an inaccessible method; report if ECC is unavailable.
Plugin availability does not establish that a review or check was performed.

Before coding, verify that the approved plan is recorded in a local commit.
If scope changes substantially, propose additions before changing the roadmap.
A batch is complete when its criteria are verified, relevant tests have run, and documentation is updated.

Maintain the tutorial with simple explanations and versioned images for usage changes.
Document purely internal checks in development and validation guides without unnecessarily extending the getting-started path.

## Audit context and limits

The local audit recorded 350 passed tests, one skipped test, and 26 IERS/ERFA warnings.
IERS supplies Earth-orientation data; ERFA supplies astronomical calculation routines.
Ruff, link checks, and distribution-content checks passed.
Four defects were reproduced with synthetic data: configuration/export collision, unhandled zero seeing, misaligned weather series, and an extreme numeric step.
Seeing describes atmospheric effects on image sharpness.
These findings motivated ECC-A, ECC-B, and ECC-C.
ECC-A now provides file checks and exports described in [EXPORTS.md](EXPORTS.en.md).
See results and limits in [VALIDATION.md](VALIDATION.en.md).
ECC-B addresses weather defects, as described in [METEO.md](METEO.en.md).
ECC-C addresses numeric parameters, as described in [PARAMETRES.md](PARAMETRES.en.md).

The local environment inherited system packages and had two conflicts outside the project, motivating ECC-D.
Cache concurrency risks came from code inspection and required dedicated ECC-F tests.
Remote GitHub checks, current vulnerabilities, and a complete history review were not performed during that local audit.

Approval covers the plan and its local commit.
It does not authorise activating external services, automatic installations, or GitHub publication.
Seestar archives remain strictly read-only.
Never fabricate data, signatures, or attestations to satisfy a check.

## Authorisation for the autonomous batch of 17 November 2026

The owner explicitly requested publication of the plan before code and GitHub updates for ECC-D to ECC-I.
This authorisation overrides the default local-only instruction for that branch alone.
Calculations and changes take place in local copies; no merge or GitHub setting change is included.
Necessary installations stay in local project environments, without a permanent service.
The published plan is `a814a49`.
