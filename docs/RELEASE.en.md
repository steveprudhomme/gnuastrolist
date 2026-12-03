# Prepare a release

[Version française](RELEASE.md)

The [versioning guide](VERSIONNAGE.en.md) defines SemVer policy and `bug`, `improvement`, and `feature` fragments.
A fragment is a structured change record; SemVer sets the release number from compatibility and change type.
First examine the calculation:

```powershell
python -B scripts/versioning.py check
python -B scripts/versioning.py preview
python -B scripts/versioning.py prepare --date 2026-11-17
```

The date is an example.
On explicit instruction, from a clean release branch, add `--apply` to the last command.
Review the diff before submitting a preparation pull request (PR).
The tool creates no commit, tag, signature, or Release.
The following items still require verification before publication.

1. [ ] Check pending fragments, calculated level, and compatibility breaks.
2. [ ] Use the tool to prepare numbers, dated notes, and `released_in` markers.
3. [ ] Keep the release PR separate from functional changes.
4. [ ] Review changes, provenance, licences, and published data.
5. [ ] Verify main protections and required checks on GitHub.
6. [ ] Verify tests, Ruff, and repository checks on Windows/Linux.
7. [ ] Update pyproject.toml, __version__, and CHANGELOG.md together.
8. [ ] Build the sdist and wheel archives.
9. [ ] Check their contents.
10. [ ] Install the wheel in a fresh environment outside the source folder.
11. [ ] Run the ten selections below offline, alone and combined.
12. [ ] Export TXT/PDF outside the sources.
13. [ ] Check the cache lock.
14. [ ] Check the retention simulation.
15. [ ] Check rejection of synthetic source archives, without accessing real Seestar storage.
16. [ ] Run branch coverage.
17. [ ] Run progressive typing.
18. [ ] Run current and historical secret checks.
19. [ ] Run a refreshed audit for each lock file.
20. [ ] Compare frozen satellite references.
21. [ ] Review limits and performance budgets without claiming validation of all observations.
22. [ ] Check ECC-A exports: new TXT/PDF, rejection of an existing report, and explicit `--overwrite` replacement.
23. [ ] Check preservation of inputs and archives with synthetic Seestar files.
24. [ ] Check ECC-B weather states with synthetic responses: partial values, provider failures, and offline mode.
25. [ ] Check that TXT/PDF retains objects and warnings.
26. [ ] Check ECC-C: an invalid parameter with forced updating is rejected without network, cache, or report replacement.
27. [ ] Outside the sources, check a valid command and budgets using the installed wheel.
28. [ ] Establish SHA-256 integrity hashes for the files actually distributed.
29. [ ] Check distributed dependencies and their notices.
30. [ ] If dependencies or executables are bundled, produce a suitable SBOM.
31. [ ] Install the hashed lock file for the Python/OS pair.
32. [ ] Then install the project without implicit resolution.
33. [ ] Run `uv pip check`.
34. [ ] Generate the inventory with `scripts/environment_manifest.py`.
35. [ ] Review secrets and personal data, including history before the first publication of a complete archive.
36. [ ] Have the PR reviewed.
37. [ ] Verify remote CI.
38. [ ] Create the tag and signatures with the maintainer's keys.
39. [ ] Publish only on the maintainer's instruction.

The ten selections are `variable_stars`, `messier`, `caldwell`, `ngc`, `bayer`,
`flamsteed`, `asteroids`, `comets`, `satellites`, and `debris`.
CI means continuous integration: automated checks.
See the [export guide](EXPORTS.en.md) and [reproducible delivery](LIVRAISON_REPRODUCTIBLE.en.md).
Never fabricate a signature.

The presence of this list does not mean its items have been completed.

For ALTMAX, check a command without a ceiling (90°), a 20°–80° zone, rejected bounds before updating, and `--alt-center` rejection with a ceiling.
Compare screen/TXT/PDF and the partial-inclusion note using the installed wheel.
The `plafond-hauteur.svg` diagram and regression tests must appear in the sdist.
