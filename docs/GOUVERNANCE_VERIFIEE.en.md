# Observed governance state — ECC-I

[Version française](GOUVERNANCE_VERIFIEE.md)

Read-only verification through the GitHub API on **17 November 2026**.
An API is an interface through which software requests information.
No setting was changed. This dated observation does not establish the current protection of the branch.

| Item | Returned state |
| --- | --- |
| Default branch | `main` |
| Protection of `main` | `protected: false` |
| Secret scanning | enabled |
| Secret push protection | enabled |
| Dependabot security updates | disabled |
| Private vulnerability reporting | disabled |

A green CI therefore did not enforce review before merging or protect the branch.
CI means continuous integration: automated checks run on changes.
These settings require a separate owner action: enable protection/rules with required checks and review, then choose private reporting and Dependabot policies.
This observation can become outdated; verify it before each release.
No confidential channel is presented as active.

## History and privacy

The two former root reports were examined locally only for their categories of data.
They contain location, date, and observing-session information. Their content is neither copied here nor declared anonymised.
They were removed from the current index and ignored, but retained on the computer.
The index is Git's list of files prepared for tracking.
They remain accessible in Git history: **no history rewriting was performed**.

The targeted secret search covered current tracked files and historical text blobs using the same rules.
A blob stores file content in Git. Diagnostics publish no values.
This detector does not cover every secret format, images, binary attachments, or personal data; it does not certify the history.
The historical check selects `.py`, `.md`, `.txt`, `.toml`, `.yml`, `.yaml`, `.json`, and `.csv` extensions.
It notably excludes `.env`, `.ini`, `.sh`, and extensionless files; its count therefore does not cover all Git text.
Future examples are produced by tests from synthetic data, and reports stay under `local/`.

## Attribution

The 19 Python files without notices have one verified Git author: Steve Prud'Homme.
They receive his SPDX GPL-3.0-or-later notice, without an added DCO signature.
SPDX identifies licences in a standard format. DCO is a contributor attestation.
Existing collective notices are retained.
Original software and third-party data remain separate; see [licences](../LICENSE-NOTICE.en.md) and the original `*_SOURCE.md` notices.
ECC-H references separately retain the SGP4 MIT notice and the IERS data package's BSD-3-Clause notice.
