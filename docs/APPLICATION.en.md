# Application service and shared report — ECC-G

[Version française](APPLICATION.md)

This guide describes an internal separation of responsibilities. Commands and options remain unchanged. No additional service is required.

![Synthetic diagram of ECC-G responsibilities](images/ecc-g-application.svg)

## Simple path

1. The command checks numbers and destinations. It preserves ECC-A and ECC-C protections before updates.
2. The application service prepares data. This service coordinates calls to the modules that perform calculations.
3. `ReportData` gathers results, weather, Moon information, and notes.
4. Text and PDF rendering receive the same data.
5. When the command exits, IERS settings and catalogue resources return to their previous state, even after an error.

The drawing is a synthetic diagram, not a screenshot or an astronomical result. Test examples are also synthetic.
Its French labels describe the flow from the command to the application service, shared report, and two renderers.
The command controls inputs and destinations. The service coordinates calculations. Both renderers use the shared report.

## Python contracts

A contract describes what an interface accepts, returns, and guarantees. CLI means command-line interface. IERS provides Earth-orientation data used by Astropy.

`application.ObservationRequest` describes calculation parameters independently of a parser or export path.
`validate()` checks numbers, the field, catalogue options, and budgets before calling any collaborator.
A collaborator is a function or component called by the service.
The CLI retains its complete preflight check before updates and exports.

`ObservationApplication.prepare_report(request, source_notes=(), seestar_root=None)` returns a `ReportData`.
This method produces neither terminal output nor a report file.
It can read catalogues and call weather collaborators according to `offline`.
Injected dependencies allow tests without real calculations or network access. Injection means explicitly supplying the functions used by a component.
The Seestar scanner retains its read-only contract.
Updates, their cache, and destination protections remain controlled by the CLI adapter and their existing modules.

`ApplicationDependencies` explicitly declares loading, calculation, and annotation functions.
A test can replace a function with `dataclasses.replace(dependencies, compute_weather_summary=fake_weather)` and construct `ObservationApplication(dependencies)`.
There is no need to modify astronomical modules.
The CLI builds these dependencies on each call from its public symbols.
A monkeypatch of `cli.compute_weather_summary`, in particular, remains effective.
A monkeypatch temporarily replaces an object during a test.

`ReportData.to_kwargs()` creates a new dictionary compatible with `render_report(**data.to_kwargs())` and `export_pdf_report(path, **data.to_kwargs())`.
It does not make a deep copy of domain objects. A deep copy would duplicate nested objects too.
The service fixes the result sequence in a tuple and preserves the count before `limit`.
This DTO, or data transfer object, is a frozen container.
It does not promise deep immutability for every object supplied by a direct caller.
The historical signatures of both renderers remain available.

`report_formatting` exposes `object_name`, `magnitude_label`, `number`, `apparent_size_label`, `reference_label`, `crossing_time_label`, and `moon_event_label`.
Both renderers use them. Former private text-renderer names remain compatibility aliases; PDF no longer imports that module.
No data or photometric rule is added or changed. Photometry concerns brightness measurements.

## Isolation and limits

`astronomical_context(offline)` uses temporary Astropy contexts for `auto_download`, `auto_max_age`, and `iers_degraded_accuracy`.
A reentrant lock serialises users of this context within the process.
A reentrant lock allows the same execution thread to enter it again.
The service protects direct calls. The CLI also encloses updates, resources, rendering, and exports.
Nested contexts restore their parent's state.

This lock does not protect external code that changes Astropy settings directly.
It does not reset Astropy's internal table caches or promise isolation between processes.
`use_catalog_resources` continues to restore resources and clear its caches according to its existing contract.

## Checks

Tests in `tests/test_application.py` cover injection without the CLI, checks before collaborators, the shared report, and TXT/PDF APIs.
They cover nested contexts and loading, weather, Moon, visibility, and inventory errors.
They also cover CLI update, rendering, and export errors.
A second command simulates online mode without any real connection.
It checks that neither resources nor offline settings leak into later commands.

The decision and its trade-offs appear in [ADR 0007](architecture/decisions/0007-service-application-rapport.en.md).
ADR means architecture decision record: a document explaining a design choice.
Check commands use the already installed Python, `PYTHONPATH=src`, and a `--basetemp` inside the worktree's `.pytest_cache`.
A worktree is a separate local working copy.
No real Seestar disk or network is used. Local check results do not constitute external scientific validation.

### Local verification results

In worktree `local/ecc-g-work`, checks used the parent `.venv` Python.
`PYTHONPATH` explicitly pointed to this worktree's `src`:

- Complete suite in the initial `.venv`: **597 passed, 3 skipped**, 27 IERS/ERFA warnings.
- Ruff: passed across the repository.
- Document, local-link, and version checks: passed.
- `git diff --check` and SVG XML parsing: passed.

The dedicated ECC-G file adds 33 deterministic cases, including parameterised cases.
The former CLI test that expected leaked IERS configuration now checks restoration of the received state.
Visibility tests now have an explicit temporary IERS fixture. A fixture supplies controlled test data or setup.
Under Astropy 6.1, two annual cases previously depended on degraded mode left by an earlier CLI call.
The astronomical engine remains unchanged.
On Windows, restricted execution refused pytest temporary directories.
Successful checks used local execution permission, still with `--basetemp` inside the worktree's `.pytest_cache` and test network blocking.
No remote check or external scientific validation is claimed.

### Final matrix supplied by the coordinator

Both environments were used read-only.
In each case, `PYTHONPATH` identified the ECC-G worktree's `src`.
This was checked by displaying the import path of `gnu_astrolist`. No package was installed or modified.

| Environment | Complete result | Warnings |
| --- | --- | --- |
| Python 3.13.6 / Astropy 8 (`local/ecc-dev`) | 597 passed, 3 skipped | 12 ERFA |
| Python 3.10.16 / Astropy 6.1 (`local/ecc-dev310-supported`) | 597 passed, 3 skipped | 87 IERS/ERFA |

From `local/ecc-g-work`, reproduce the historical checks with these PowerShell commands:

```powershell
$env:PYTHONPATH = (Join-Path $PWD 'src')
& ../ecc-dev/Scripts/python.exe -m pytest --basetemp=.pytest_cache/ecc-g-313-final -o cache_dir=.pytest_cache/ecc-g-cache313
& ../ecc-dev310-supported/Scripts/python.exe -m pytest --basetemp=.pytest_cache/ecc-g-310-final -o cache_dir=.pytest_cache/ecc-g-cache310
& ../ecc-dev/Scripts/python.exe -m ruff check .
& ../ecc-dev/Scripts/python.exe scripts/check_repository.py
git diff --check
```

Warnings come from bundled tables and the dates used; tests downloaded no tables.
The 33 ECC-G cases and two targeted corrections to existing tests are included in each version's 597 passes.

## Final review: direct service and concurrency

The service also rejects non-integer/Boolean limits and out-of-range GP ages before calling collaborators.
GP means general perturbations: the orbital elements used for satellites.
IERS and resource contexts share a single reentrant lock.
Calling the service inside a resource context can no longer invert two locks against a concurrent CLI command.
The CLI turns a lock timeout into a readable error, with exit code 2.

The common order also includes the cache: application context, then cache lock, then validation/publication.
Direct calls follow this order too.
