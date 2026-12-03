# Reliable weather and partial data — ECC-B

[Version française](METEO.md)

GNU Astrolist adds weather information from two sources to the astronomical list.
Open-Meteo provides general weather conditions. 7Timer! ASTRO provides astronomical indices.
These forecasts are informative: they do not filter objects.

**Seeing** describes atmospheric image blur. **Transparency** describes how well the atmosphere lets light through.
An **index** is a score used for comparison, not a probability.

## Complete, partial, or unavailable data

Valid responses are kept one variable at a time.
Temperature can therefore appear while cloud cover is unknown. Transparency can remain available without seeing.
A missing value is never replaced with zero. A real zero remains a valid measurement.

Null values, incorrect types, non-finite numbers, and values outside accepted ranges are omitted.
A **données partielles** warning means “partial data”.
A series with a different length from its time list is discarded entirely.
The software does not guess which time belongs to each value.
An invalid, duplicate, or non-increasing timeline makes that provider's series unusable.

Warnings concern the received response, not only the period where a value appears.
Missing data in one period do not erase valid measurements in another.
If both sources are unavailable, weather summaries say so.
Expected transport or data errors still allow the astronomical list to be produced.
Unexpected programming errors are not silently presented as weather failures.

States and warnings match in terminal, TXT, and PDF reports.
Unknown cells use a dash. `--offline` takes priority: no weather request is made.
The interface remains French; English documentation does not translate its actual labels.

## Dew: compare matching times

Only times with valid **temperature, dew point, and humidity together** are used.
The **dew point** is the temperature at which water vapour can start to condense.

Synthetic example, not a real forecast:

| Time | Temperature | Dew point | Humidity | Use for dew |
| --- | --- | --- | --- | --- |
| 21:00 | 5 °C | Missing | 70% | Incomplete set: discarded |
| 22:00 | 20 °C | 10 °C | 70% | Complete set: kept |

The usable difference is 20 − 10 = 10 °C.
The 5 °C value at 21:00 is never compared with the 10 °C value at 22:00.
Here, the level is `faible` (“low”) **for the only complete measurement**, with a missing-data warning.
This does not guarantee conditions during unmeasured hours.

Existing thresholds are unchanged:

- `très élevé` (“very high”): minimum difference at most 1 °C or maximum humidity at least 95%.
- `élevé` (“high”): difference at most 2 °C or humidity at least 90%.
- `modéré` (“moderate”): difference at most 4 °C or humidity at least 80%.
- `faible` (“low”): otherwise.

These extremes use complete sets within the period only.
Without a complete set, risk remains unknown. It never defaults to “low”.

## Times and fallback periods

Timestamps with a UTC offset or `Z` are converted to the site's time zone.
UTC is the reference time scale used here; `Z` denotes a zero UTC offset.
The offset is not merely replaced.
A civil time without an offset must exist and identify one unique instant.
Ambiguous or nonexistent times during clock changes are rejected.
The software does not invent a daylight-saving or standard-time choice.
Two occurrences with different explicit offsets can identify two valid, distinct instants.

With valid solar times, evening covers the three hours after sunset.
Before-dawn covers the three hours before sunrise the next day.
If solar times are missing, conventional periods of **20:00–23:00** and **03:00–06:00 local time** are used.
A warning announces this fallback.
These periods do not prove that night or dawn exists, particularly near the poles.
Valid solar times can still support 7Timer indices when Open-Meteo hourly measurements are unusable.

General weather averages use each variable's valid values within the period, including its boundaries, without interpolation.
Interpolation would estimate values between known samples; it is not performed here.
Precipitation uses the highest forecast probability.
7Timer quality indices retain the conversions documented in the [README](../README.en.md).
They are neither probabilities nor on-site measurements.

## Technical response checks

Each response is limited to **2 MiB**, with a 10-second socket timeout per request.
A socket timeout limits a network waiting operation, not necessarily the complete request duration.
Used series are limited to **1,000 samples**.
The client requests uncompressed responses and rejects unexpected HTTP encodings.
It does not decompress an unsolicited compressed response.
Invalid JSON, duplicate keys, and non-standard JSON constants NaN/Infinity are rejected.
JSON is a structured text format used by these services.

The following ranges are application acceptance safeguards, not exhaustive scientific validation of forecasts:

| Used field | Accepted range | Expected unit when supplied |
| --- | --- | --- |
| Temperature and dew point | −150 to 100 | °C |
| Clouds, humidity, precipitation probability | 0 to 100 | % |
| Wind | 0 to 1,000 | km/h |
| Seeing and transparency | Integer categories 1 to 8 | ASTRO categories |
| Lifted index | −10, −6, −4, −1, 2, 6, 10, 15 | ASTRO categories |
| ASTRO forecast lead time | 0 to 72 hours from initialisation | Hours |

Booleans and numeric strings are not treated as measurements.
If `hourly_units` is supplied, a missing or incompatible unit excludes the affected variable.
No arbitrary conversion is performed.
Without this dictionary, the units explicitly requested from the provider are used.

Tests use synthetic responses only. They do not prove present service availability.
This work adds no weather archive, provider, or cache.
ECC-A export protections and read-only Seestar archive rules still apply.
