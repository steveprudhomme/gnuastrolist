# Privacy

[Version française](PRIVACY.md)

## Seestar acquisitions

With `--seestar-path`, acquisition names and sizes are examined locally.
Images and their FITS headers are not read, and no persistent cache is created.
A FITS header describes an astronomical file's contents.
Reports contain the Seestar root path and per-object statuses.
Keep them in `local/`, outside archives and Git.
Tests use only synthetic archives; no personal inventory is published.

GNU Astrolist processes catalogues and astronomical calculations locally.
IERS tables describe Earth orientation.
Without `--offline`, it contacts Open-Meteo and 7Timer! with the requested latitude and longitude.
Astropy can also update its IERS tables.
Services receive the usual network connection information, including the IP address.
No account or application telemetry is added.
Telemetry means automatic collection of information about software use.

`--offline` disables these application connections, including catalogue updates.
`--update-catalogs never` disables only those updates: weather can still contact its providers.
With `if-stale` or `force`, providers of selected catalogues receive requests and the IP address, without a Seestar inventory.
These providers are CDS/VizieR/SIMBAD, OpenNGC/GitHub, HYG/GitHub, NASA/JPL, MPC, and CelesTrak.
The UNOOSA register and CBAT observations are local imports, without online reading.
Reconstruction scripts are separate tools.
They can download their sources when a URL or `--fetch-simbad` is used.

## Catalogue cache

A hash helps identify a file's contents.
The cache stores public responses, hashes, dates, and provider status in the directory selected with `--catalog-cache-dir`.
Never choose the Seestar drive.
The retention command transmits no data and simulates its actions by default.
The cache can reveal which catalogues were consulted and when.

## Shared reports and history

TXT/PDF reports contain the observing location and times, among other information.
Keep personal output in `local/`, which Git ignores.
Do not attach a personal report or home coordinates to an issue without removing personal information.
Expected result: the shared report reveals no personal information.
Coordinates in README examples are public examples for Laval.
The old `rapport.txt` and `rapport.pdf` are removed from current tracking and ignored.
They remain on the computer and in Git history.
This operation does not erase a past publication.
The [governance record](docs/GOUVERNANCE_VERIFIEE.en.md) explains the history check's scope and observed GitHub settings.
