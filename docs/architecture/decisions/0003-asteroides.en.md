# 0003 — Separate moving orbits from fixed catalogues

[Version française](0003-asteroides.md)

Status: accepted locally, 2026-11-17.

Asteroids change position and brightness.
Filtering on absolute magnitude H or reusing a fixed coordinate would produce incorrect lists.
H describes brightness at reference geometry, rather than the apparent brightness at the observing time.

`AsteroidOrbit` retains JPL elements; `asteroids.py` calculates position and magnitude at each instant, in batches, with dependencies already in use.
Orbital elements describe an orbit. Magnitude measures brightness.
`AsteroidTarget` retains only the rendering record at the reference instant.
The fixed engine explicitly rejects this type.
`selection.py` defers the V filter to the moving-object engine. V denotes the visual photometric band.
The CLI, or command-line interface, then combines results for shared sorting.

A compressed copy of the first 1,000 numbered asteroids ensures offline operation.
A local SBDB JSON file can replace it, without mutation or hidden network access.
Schema, units, duplicates, and time limits are checked.
Installable archives include data, notices, and comparison fixtures, which are fixed test inputs.

This choice costs accuracy limited by two-body propagation, explicitly displayed, and manual element updates.
Two-body propagation models gravitational motion using two bodies.
It does not replace Horizons for precise pointing.
The model adds no seasonal date calculated using the fixed-object method.
The Seestar identifier `MPC4` distinguishes Vesta from `M4`; a number alone never proves identity.

See [the guide and its limits](../../ASTEROIDS.en.md).
