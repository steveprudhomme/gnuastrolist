# Governance

[Version française](GOVERNANCE.md)

The principal maintainer is [Steve Prud'homme](https://github.com/steveprudhomme).
Contributions, discussions, and decisions use repository issues and pull requests.
No response time is guaranteed.

The contribution cycle follows Goal / Produce / Submit / Wait / Repeat, described in the [contribution guide](CONTRIBUTING.en.md).
An architecture, scientific method, licence, or data contract change requires a documented decision in `docs/architecture/decisions/`.
A decision states the context, options, choice, consequences, and validation.
A data contract defines expected information and exchange rules.

Non-trivial changes must be reviewed before merging.
If no other reviewer is available, the maintainer documents their own review.
A green CI result alone does not constitute scientific validation.
CI means automated execution of software checks.

Before publication, separately check branch protections, required checks, and private vulnerability reporting.
Repository files do not guarantee these GitHub settings.
Tags named `vMAJOR.MINOR.PATCH` identify only versions actually published.
A tag is a named reference in Git history.

Version numbers follow the [versioned SemVer policy](docs/VERSIONNAGE.en.md).
CI checks fragments and release preparation consistency.
Local calculation and preparation authorise neither merging, tagging, nor a Release.
These actions remain separate maintainer instructions.
A Release is a release published on GitHub.

The [ECC-I record of 17 November 2026](docs/GOUVERNANCE_VERIFIEE.en.md) gives the settings actually observed and their limitations.
It also states the owner decisions still needed.
Publication of the independent batch authorises no merge.

Read the [DCO explanation](DCO.en.md) to understand contribution attestation.
Apply the [bilingual writing charter](docs/redaction/README.en.md) to project documents.
