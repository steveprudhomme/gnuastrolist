# Reproducible environments and delivery — ECC-D

[Version française](LIVRAISON_REPRODUCTIBLE.md)

The project has four lock files with exact versions and integrity hashes: Windows/Linux x86-64, Python 3.11/3.13.
A lock file fixes dependency versions for a specified environment.
NumPy is a direct dependency because the code imports it directly.
The reconstruction procedure is in the [lock file guide](../requirements/README.en.md).

The historical `.venv` inherited system packages and had conflicts from another application.
It is retained.
Delivery checks now use environments without system packages, created under `local/`.
No tool is installed globally.

## Procedure

1. Install a recent patch of the selected Python version.
2. Create an isolated environment using the lock file guide.
3. Install the matching file with `--require-hashes`.
4. Install the project with `--no-deps --no-build-isolation`.
5. Check `pip check`, or `uv pip check` in the managed environment.
6. Run tests and repository checks.
7. Build wheel and sdist archives.
8. Check their contents.
9. Install the wheel in a separate environment.
10. Outside the source folder, run all ten selections and offline exports.
11. Produce the local inventory:

```powershell
local/ecc-dev/Scripts/python scripts/environment_manifest.py --dist dist --output local/environment-manifest.json
```

The inventory contains runtime dependencies, their declared licences, and archive/lock hashes.
It contains neither personal paths nor a Seestar inventory.
It is neither a standardized software bill of materials (SBOM) nor a signature.
A Python package that does not redistribute dependencies does not relicense them.
A future standalone distribution must produce suitable notices and an SBOM.

## Initial validation before raising the minimum version

Windows, isolated environments: 564 tests passed and three were skipped under Python 3.13.6 and Python 3.10.16.
Python 3.13.6 used Astropy 8.0.2 and NumPy 2.5.5.
Python 3.10.16 used Astropy 6.1.7 and NumPy 2.2.6.
IERS/ERFA warnings vary with tables and versions: 12 under 3.13, 87 under 3.10.
IERS supplies Earth orientation tables; ERFA provides astronomical routines.
No warning is hidden.

This machine's old 3.10.0 interpreter fails when starting pytest 9.2.0, before application tests.
It is not used as a validated delivery environment.
The dependency lock does not freeze the interpreter itself.
Its exact version is recorded in the inventory.
Check Linux results and latest commits in CI, the automated checks, rather than extrapolating from Windows trials.

## Compatibility approved after the ECC-E audit

The owner approved a **Python 3.11 minimum**.
The 3.10 lock files are removed: Pillow/filelock fixes required Python 3.11.
Pillow >=13 for PDF rendering and filelock >=4.2.1 for audit tools set the corrected minimum versions.
The matrix now targets 3.11/3.13.
The 3.10 trials above are historical evidence, not current support.

The inventory requires an existing parent folder under `local/`.
It rejects links and collisions and publishes atomically, without exposing a partially written inventory.
To replace an existing inventory, add `--overwrite`.
This option never authorizes overwriting a source.
