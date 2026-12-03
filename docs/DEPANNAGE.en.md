# Find help from the symptom

[Français](DEPANNAGE.md) · [Documentation](README.en.md)

## No objects match the criteria

The displayed message is `Aucun objet du catalogue ne satisfait les critères.`
It can describe a normal result. An object must meet several conditions at the same calculated instant.

1. Check the date and time range in your command.
2. Check the azimuth and altitude limits.
3. If a magnitude is missing, read the catalogue notes.
4. To examine the brightness filter, run again with `--all-magnitudes`.

Expected result: the report lists selected objects or confirms an empty list.
`--all-magnitudes` changes the selection. It is not an error correction.
An empty result does not prove that no celestial object exists in that direction.

## Directions seem to ignore my limits

With `--az-min 0 --az-max 360`, all directions are allowed.
Azimuth is direction around the horizon: north 0°, east 90°, south 180°, west 270°.

1. Read the report's `Champ de vision` line.
2. Compare that line with the requested limits.
3. To examine the southwest, try `--az-min 180 --az-max 270`.

Expected result: the horizontal region extends from south towards west.
This setting does not guarantee that an object will be found.
Start and end positions can be outside the field.
For a satellite, coordinates at the retained instant must meet the field limits.

## Some weather information is missing

The `--offline` mode disables application connections.
A provider can also lack data for the requested date.

1. Check whether the command contains `--offline`.
2. Read the weather warnings in the report.
3. Check the dates covered by the available forecast.

Expected result: you can distinguish missing data from poor weather conditions.
A missing value does not mean zero.
The [weather guide](METEO.en.md) explains sources and limits.

## A satellite does not appear

Orbital elements can be too old. A magnitude filter can also exclude a satellite whose brightness is unknown.

1. Read the report's exclusion notes.
2. Check the date of the orbital elements used.
3. To keep unknown magnitudes, use `--all-magnitudes`.

Expected result: remaining exclusions are explained in the notes.
The [satellite guide](SATELLITES.en.md) describes updates and their limits.
Do not remove a provider block to repeat requests in a loop.

## An ERFA warning appears

ERFA is a library used for some astronomical calculations.
The `dubious year` message calls for a time-conversion check.
It alone does not prove that an empty result is incorrect.

1. Copy the message without personal paths.
2. Record the software version and requested date.
3. Check whether the program completes the report.
4. Consult [ERFA issue 17](https://github.com/steveprudhomme/gnuastrolist/issues/17).

Expected result: the report distinguishes a warning from a program failure.
Do not hide every warning to remove this message.

## A report or Seestar storage causes a problem

The [export guide](EXPORTS.en.md) describes replacement refusals and protected paths.
The [Seestar guide](SEESTAR.en.md) explains acquisition status.
Keep outputs on the computer. Create no report or cache on Seestar storage.

If the problem remains, prepare a minimal command without private data.
Use public or synthetic data for the report.
