# Parameters checked before processing — ECC-C

[Version française](PARAMETRES.md)

The command checks numeric settings, calendar, field, sample budgets, and update configuration before processing.
It does this before changing IERS policy, updating catalogues, requesting weather, or producing a report.
IERS supplies Earth-orientation data used in coordinate calculations.
A rejection at this stage preserves reports and creates no cache.
The [ECC-A input and destination protections](EXPORTS.en.md) remain active.

## Accepted ranges

| Setting | Range |
| --- | --- |
| Latitude | −90 to 90 degrees |
| Longitude | −180 to 180 degrees |
| Minimum/maximum azimuth | 0 to 360 degrees |
| Minimum/maximum altitude and vertical field centre | 0 to 90 degrees; minimum ≤ maximum |
| Ground-site elevation | −1,000 to 10,000 metres |
| Satellite filter's maximum solar altitude | −90 to 90 degrees |
| Magnitude limit | Any finite number, including negative values; omission allowed |
| Time step | 1 microsecond to 24 hours |
| Row count `--limit` | Strictly positive integer, or no limit |
| Retrieval ages/maximum GP epoch difference | Strictly positive, finite, at most 23,999,999,976 hours |

**Azimuth** is a direction measured from north towards east.
Object **altitude** is its angle above the horizon. Site **elevation** is its height above the ground reference.
**Magnitude** expresses brightness: smaller numbers mean brighter objects.
**GP** means general perturbations: satellite orbital elements used by the propagation model.
An **epoch** is the reference date of those elements.

NaN and infinities are rejected. These special numeric values do not describe a usable finite measurement.
Numeric APIs also reject booleans and strings as coordinates, magnitudes, or time steps.
The hour-duration parser accepts numeric command-line strings, but not JSON booleans.
The age bound corresponds to the days representable by Python's `timedelta` duration type.
It does not guarantee accuracy for a forecast that distant.

Site elevation describes an observer on Earth. The software does not handle an observer aboard a satellite.
Input checks do not replace the documented scientific limits of models and catalogues.

## Field ceiling for smart telescopes

`--min-altitude 20 --max-altitude 80` defines a zone from 20° to 80°, including both boundaries.
Without the new option, the effective ceiling is 90°.
Field centre and height are calculated from these two limits.
A zero-width vertical zone is accepted, like the older `--min-altitude 90` case.
It requires a sample exactly at that altitude, within numeric tolerance.

Both limits must be finite and satisfy `0 ≤ minimum ≤ maximum ≤ 90`.
An explicit ceiling cannot accompany `--alt-center`, which moves the field.
Without `--max-altitude`, that older setting keeps its behaviour, including movement of the lower boundary.
The `--fov-v` alias is still accepted.

The same validation applies to `ObservationRequest.max_altitude` and `FieldOfView.from_automatic_center(maximum_altitude_deg=...)`.
`None` means no new ceiling: the effective value is 90°, and the historical advanced centre remains allowed.
The new request field is added last. Existing Python parameter positions are unchanged.

This ceiling controls the search, not the mount.
An object is proposed when at least one sample is in the field.
Its altitude at the start or end can exceed the ceiling.
Existing “rises/sets” times still concern the lower limit, not a complete passage below the ceiling.
The program certifies neither a whole exposure nor mechanical accessibility.

## Time step and sample budget: two separate limits

The **time step** is the interval between calculations. The **budget** limits their number.
`--sample-minutes` controls fixed objects, asteroids, and comets.
`--satellite-step-seconds` controls satellites and debris.
Their units differ, but their physical representation limit is the same.

The step is validated before conversion, then rounded to Python's microsecond precision.
The exact instant count is calculated **in UTC before allocation**, including start and end without a duplicate boundary:

```text
count = ceiling(duration_in_microseconds / step_in_microseconds) + 1
```

- Fixed objects and small bodies: at most **2,000 instants**.
- Satellites and debris: at most **20,000 instants**.

A representable step can still exceed the budget over a long interval.
To reduce the count, increase the step or shorten the interval.
`--limit 3` changes display only, not calculation work. It does not bypass the budget.
In a mixed selection, each family must meet its budget.
An absent family's budget is not enforced. An invalid numeric step remains an input error.

Windows of time are converted to UTC before counting.
The same civil-clock interval can last 23 or 25 hours across a clock change.
Actual elapsed hours determine the count.
Ambiguous or nonexistent civil dates/times remain rejected by the calendar reader.

## Examples

This valid command deliberately requests an empty list without network access:

```powershell
gnu-astrolist --date 2026-11-17 --time-range 21:00-22:00 --lat 45 --lon 0 --az-min 0 --az-max 360 --min-altitude 10 --objects messier --max-magnitude -20 --sample-minutes 10 --offline
```

Over one hour, a ten-minute step gives seven instants. A one-minute step gives 61.
In contrast, `--sample-minutes 1e-20` is too small to represent.
`--sample-minutes 0.001` exceeds the 2,000-instant budget over that hour.
These commands are rejected before updates, even with `--update-catalogs force`.
Adapt the example date to your observation.

## Catalogue configuration

Mode, paths, and ages are checked before the update function is called.
An empty cache path or one containing a null character is rejected.
Unknown sources, incorrect types, and invalid ages are also rejected.
For example, JSON `true` does not mean a one-hour delay.
Explicit options keep priority over the configuration file. The final applied value is validated.
See [catalogue update settings](CATALOG_UPDATES.en.md).

## Scope of checks

Fixed-object, small-body, satellite, and Moon engines reuse site and time-window checks.
This includes empty selections where their APIs provide them.
Sample generation uses the same counting logic.
Catalogue files are not fully decoded during this preliminary check.
Their readers still validate content, orbits, and provenance.
A later data error therefore does not prove that all preceding processing was cancelled.
Exports remain atomic per file: one completed file is published in one filesystem operation.

Tests use synthetic settings, configurations, and Seestar archives.
No test requires the real USB disk, which remains a read-only source.
