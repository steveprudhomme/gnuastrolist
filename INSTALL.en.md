# Installation and development

[Version française](INSTALL.md)

Python 3.11 or later is required.
From the repository root, create an isolated environment; catalogues are included in the package.

For reproducible development or releases, use the [lock files with hashes](requirements/README.en.md).
Choose the file for your platform and Python version.
The commands below freely install versions within compatible ranges, without locking every version.

An isolated environment separates project dependencies from other software.
A lock file fixes versions; hashes help verify downloaded files.

1. Create the environment:

   ```powershell
   py -m venv .venv
   ```

2. Install the project and development tools:

   ```powershell
   .venv\Scripts\python -m pip install -e ".[dev]"
   ```

3. Run the tests:

   ```powershell
   .venv\Scripts\python -m pytest
   ```

4. Check the code with Ruff:

   ```powershell
   .venv\Scripts\python -m ruff check .
   ```

5. Build the package:

   ```powershell
   .venv\Scripts\python -m build
   ```

Expected result: tests and Ruff pass; the build produces package archives.

On Linux/macOS, use `python3 -m venv .venv`.
Then replace `.venv\Scripts\python` with `.venv/bin/python`.

Initial installation downloads dependencies.
Astronomical calculations and catalogues then work with `--offline`.
Without that option, requested coordinates are sent to weather providers; see [privacy](PRIVACY.en.md).

See the [tutorial](docs/TUTORIEL.en.md) for a complete example.
The [validation checks](docs/VALIDATION.en.md) explain the scope of tests.
