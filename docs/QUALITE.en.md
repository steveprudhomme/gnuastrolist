# Automated checks — ECC-E

[Version française](QUALITE.md)

Ordinary tests remain offline.
Seestar archives used in tests are synthetic.
Temporary files remain inside the project.

## Measured coverage

Coverage measures which code is exercised by tests.
The first isolated Python 3.13 measurement gives 90%, combining lines and branches, with 566 tests.
The initial combined threshold is 88%.
Separate thresholds require 90% of lines and 82% of branches; initial measurements were 91.71% and 84.85%.
Critical modules require 90% of lines AND 90% of branches in `validation.py`, `report_files.py`, and `weather.py`.
Older generators remain included. No artificial exclusion inflates the result.
Thresholds do not replace security or public-output tests.

```powershell
python -m pytest --basetemp=local/test-tmp --cov --cov-branch --cov-report=json:local/coverage.json
python scripts/check_coverage.py local/coverage.json
python -m mypy
python -m ruff check .
python scripts/check_secrets.py
```

Strict typing checks begin with the validation module and shared report model.
Typing checks compare declared data types with code use.
Astropy and NumPy dependencies fall outside this initial scope; complete typing is not claimed.
Ruff adds B006/B008/B018/B019 rules for default-value problems, ineffective expressions, and method caches.

## Secrets and dependencies

The local detector targets private keys and common token formats in tracked files.
It prints only the file and rule, never the secret.
It does not detect every secret. Passing does not certify history.

The refreshed audit checks public advisories for each complete lock file:

```powershell
python -m pip_audit -r requirements/py313-windows.txt --require-hashes --disable-pip
```

This check needs a network connection and remains separate from pytest.
No known advisory on a particular date does not guarantee the absence of vulnerabilities.
Continuous integration (CI) runs all four Python/OS combinations and installs using hashes.
Each job is limited to 15 minutes and checks types, secrets, and dependencies.
GitHub actions are pinned to verified official revisions.

The versioning check also compares the pull request (PR) with its base commit.
Code, dependency, policy, and workflow changes require a fragment, a short structured change record.
Release preparation must match the base's fragments.
Git history is fetched read-only for this check.
Coverage of `scripts/versioning.py` forms part of the shared report, with thresholds of 90% of lines and 85% of branches.

After owner approval, the matrix targets Python 3.11/3.13.
Vulnerable 3.10 lock files are removed.
No advisory is ignored to make the check pass.
