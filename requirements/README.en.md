# Development and delivery lock files — ECC-D

[Version française](README.md)

The DITA manual builder uses `markdown-it-py==4.3.0`.
This development dependency is already present in all four lock files.
Declaring it explicitly changes no locked versions or integrity hashes.

These four files fix versions and integrity hashes for Windows/Linux x86-64, Python 3.11/3.13.
They include development tools.
They are not universal constraints for every platform or architecture.
Application compatibility ranges remain in `pyproject.toml`.

From the project root, create an environment without system packages:

```powershell
py -3.13 -m venv local/ecc-dev
local/ecc-dev/Scripts/python -m pip install --require-hashes -r requirements/py313-windows.txt
local/ecc-dev/Scripts/python -m pip install --no-deps --no-build-isolation -e .
local/ecc-dev/Scripts/python -m pip check
```

On Linux, use `python3.13 -m venv local/ecc-dev`, `bin/python` paths, and the `py313-linux.txt` lock file.
For Python 3.11, choose the `py311-*` lock file.
Do not use `--system-site-packages`.
The historical `.venv` remains preserved but no longer demonstrates delivery reproducibility.

After an approved update, rebuild all four lock files:

```powershell
local/ecc-dev/Scripts/python -m pip install uv==0.13.9
local/ecc-dev/Scripts/python scripts/lock_dependencies.py
```

1. Review the differences.
2. Run audits for all four targets.
3. Run tests for all four targets.
4. Commit the lock files together.

Do not edit hashes manually or ignore an audit failure.
Resolution consults public PyPI metadata.
Ordinary tests do not query it.

After building, `scripts/environment_manifest.py` produces an inventory under `local/`.
It lists runtime dependencies, declared licences, and archive/lock hashes.
Unknown licences remain unknown.
This inventory is neither a signed attestation nor a validated standardized software bill of materials (SBOM).
A suitable SBOM remains required before distributing bundled dependencies or executables.

### Compatibility and security as of 17 November 2026

The owner approved a **Python 3.11 minimum**.
The 3.10 lock files are removed because they retained vulnerable dependencies without compatible fixes.
Pillow >=13 and filelock >=4.2.1 establish corrected minimum versions.
Earlier 3.10 results remain compatibility history only.
Before delivery, repeat the refreshed audit for all four lock files.
