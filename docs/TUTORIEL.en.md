# Tutorial: astronomical catalogues and validation

[Version française](TUTORIEL.md)

## Find the help you need

The [writing guide](redaction/README.en.md) explains how we write project documents in French and English.
The software still shows French labels. This guide explains them in English.

![Synthetic diagram: choose a task, read in either language, and check the result](images/documentation-bilingue.svg)

This is an explanatory diagram, not an application screenshot.
Choose a task, read matching steps in one language, then check the result.
Documents serve four needs:

1. To **learn**, follow a tutorial, like this page.
2. To **do a task**, follow a how-to guide, such as [exporting reports](EXPORTS.en.md).
3. To **check a detail**, read a reference, such as [parameter limits](PARAMETRES.en.md).
4. To **understand why**, read an explanation, such as [the architecture](ARCHITECTURE.en.md).

These four needs follow **Diátaxis**, a way to organise documentation.
For a problem, start with [troubleshooting by symptom](DEPANNAGE.en.md).
The diagram may keep French labels. The reading path and four needs are fully explained above in English.
Older content is being migrated. See the [migration tracker](redaction/MIGRATION.en.md).
No beginner trial or full accessibility certification is claimed by this translation.

### Open the manual from the README

The help diagram above shows the path: choose a task, read, then check the result.

1. Open the [project README](../README.en.md).
2. Find the **Reference manual** section.
3. Choose **Complete user guide**.

Expected result: the user guide is open, with its detailed explanations.
You can also read a complete PDF copy from the README.

1. In the README, find **Reference manual**.
2. Choose **Complete manual — English PDF**.
3. Use GitHub's download button to save the PDF on your computer.
4. Open the downloaded file in your PDF reader.

Expected result: the complete PDF manual is open.
This reference copy is versioned and checked.
Full reconstruction stays under `local/`. It does not publish its files to GitHub automatically.

## Build the manual in four formats

The manual explains how to use the software.
**Building** the manual means transforming its sources into files you can read.
**DITA** sources organise text, images, and links into topics.
The same command prepares French (`fr`) and English (`en`).
It writes to your computer. It publishes nothing on the Internet.

![Synthetic diagram: DITA sources become a PDF, an HTML5 site, man pages, and a GNU Info file](images/publication-dita.svg)

This is a synthetic diagram, not a screenshot or evidence of a successful build.
DITA sources lead to four formats.
DITA Open Toolkit uses PDF2 with Apache FOP for PDF, then HTML5 for browser pages.
Another transformation prepares command `man` pages.
The Texinfo branch produces GNU Info, a manual you navigate with a special reader.
All these files go into a new project folder on the computer.
Diagram labels are in French and English.

### 1. Prepare with a helper

Prerequisite: a helper has already configured the publishing tools.
These include Python, DITA Open Toolkit, its PDF2 transformation with Apache FOP, its HTML5 transformation, and Texinfo tools.
This path does not install them.
Detailed settings are in the [DITA manual publishing guide](dita/README.en.md).

1. Open PowerShell in the project folder on the computer.
2. Ask your helper to confirm that the tools are ready.
3. Check that `local` exists in the project.
4. Check that `local/manual-publication` does not exist yet.

Never run this command from the photo disk or a Seestar archive.
Never choose that disk as the destination.
The output folder must be new. Do not create it by hand.
If that name already exists, ask your helper for another new folder.
Keep your existing files.

### 2. Run one command

1. Copy this command into PowerShell:

   ```powershell
   python scripts/publish_manual.py --output local/manual-publication
   ```

2. Wait for the command to finish.
3. If an error appears, ask for help with the displayed message.

Do not announce success when the command fails.
Expected result after a successful build: the following files exist in the project.
Each path starts at the project folder.

| Format | French | English |
| --- | --- | --- |
| PDF to read | `local/manual-publication/fr/pdf/manual-fr.pdf` | `local/manual-publication/en/pdf/manual-en.pdf` |
| HTML5 for the browser | `local/manual-publication/fr/html5/index.html` | `local/manual-publication/en/html5/index.html` |
| Main command's man page | `local/manual-publication/fr/man/man1/gnu-astrolist.1` | `local/manual-publication/en/man/man1/gnu-astrolist.1` |
| Cache command's man page | `local/manual-publication/fr/man/man1/gnu-astrolist-cache.1` | `local/manual-publication/en/man/man1/gnu-astrolist-cache.1` |
| GNU Info | `local/manual-publication/fr/info/gnu-astrolist-fr.info` | `local/manual-publication/en/info/gnu-astrolist-en.info` |

### 3. Read the files

**PDF** keeps a page-based layout.
**HTML5** opens in a browser, like a local Web page.
**man** pages explain commands in a manual reader.
**GNU Info** lets you navigate a manual using menus and cross-references.
A cross-reference leads to another part of the manual.

1. Open `local/manual-publication/fr/pdf/manual-fr.pdf` in your PDF reader.
2. Check that you can read the title and a page of the French manual.
3. Open `local/manual-publication/fr/html5/index.html` in your browser.
4. Follow a link to a French manual topic.
5. Open `local/manual-publication/en/pdf/manual-en.pdf` in your PDF reader.
6. Check that the title and explanations are in English.
7. Open `local/manual-publication/en/html5/index.html` in your browser.
8. Follow a link to an English manual topic.

English examples retain the software's actual commands and French labels.
They do not provide an English interface.
For `man` and GNU Info, ask for help choosing suitable readers for your computer.
Reading commands are in the [publishing guide](dita/README.en.md).
Do not simply rename a `.1` or `.info` file to PDF.

These steps describe checks to perform, not a demonstration already completed successfully.
File presence proves neither an accessibility audit nor a trial with a beginner.
Older LaTeX results, where cited in the history, remain results from that earlier pipeline.
They do not validate this new build.

## Next improvements with ECC

ECC provides methods to prepare, test, and check software changes.
Each work group has a label, from **ECC-A** to **ECC-I**.
These labels appear in the [work list](../ROADMAP.en.md).

![Choose an ECC step, carry it out, then check it](images/parcours-ecc.svg)

This explanatory diagram is not an application screenshot.
It shows the path from an unfinished step to its implementation and checks.

1. Ask “What is the next step?”
2. Read the answer naming **use ECC** and the first unfinished label.
3. Find that label in the work list.
4. After changes, check the tests.
5. Explain the result.
6. Tick a step only when it is finished.

**ECC-A** protects files. **ECC-B** checks weather. **ECC-C** checks command settings.
**ECC-D** makes installation reproducible. **ECC-E to ECC-I** check tests, caches, calculations, and guides.
All nine groups are approved. The boxes show completed changes.
The roadmap records their integration into the main version.
Developer details are in the [ECC guide](DEVELOPPEMENT_ECC.en.md).

## Start here: prepare an evening, step by step

### Get the same tools with ECC-D

An **environment** is a box containing the software's tools.
A **lock file** lists their exact versions.
This prevents another program's tools from changing our result.

![Create an isolated box using the correct tool list](images/environnement-ecc-d.svg)

The diagram is explanatory. It shows a version list leading to an isolated environment and checks.

1. With someone who knows Python, choose the Windows or Linux list.
2. Create a new box in `local` on the computer, outside the photo disk.
3. Install the selected list.
4. Check the tests before preparing your evening.

The [installation commands](../requirements/README.en.md) are in the developer guide.

### Check settings with ECC-C

**Settings** tell the software where and when to look.
The **step** is the time between two calculations.
A ten-minute step means calculating a position every ten minutes, then checking the interval's end too.

![Check settings before preparing the report](images/parametres-ecc-c.svg)

This is a synthetic explanatory diagram, not a screenshot.
It shows settings being checked before downloads or report creation.

1. Start with the usual step: `--sample-minutes 10`.
2. If the program reports too many instants, increase this number or shorten the interval.
3. If a setting is invalid, correct the command.
4. Use ordinary numbers, such as `45`, `-73.68`, and `10`.

A smaller step requires more calculations.
The software rejects invalid settings before downloading catalogues or writing a report. It keeps the older report.
Do not use `nan` or `inf`. They do not give usable values for your observation.
Over one hour, a one-minute step gives 61 instants, including start and end.
Limits are 2,000 instants for slow objects and 20,000 for fast satellites.
Displaying only three rows does not reduce these calculations.
The [developer details](PARAMETRES.en.md) explain the limits.

### Understand incomplete weather with ECC-B

Sometimes a weather service sends an empty cell or an incorrect value.
The software keeps what it can read and shows a **warning**, a message explaining what is missing.
A dash does not mean zero.

![Compare temperature, dew point, and humidity from the same hour](images/meteo-fiable-ecc-b.svg)

This diagram uses invented values. It is not a real forecast.
It shows that dew checks use three values from one time, never values borrowed from different hours.

1. Read values and warnings in the terminal, TXT, or PDF.
2. For dew, check temperature, dew point, and humidity at the same hour.
3. If one is missing, leave the set incomplete.
4. If solar times are missing, read the warning about fallback periods.

The **dew point** is the temperature at which water in the air can begin forming drops.
The software does not borrow a missing value from another hour.
Without a complete set, it leaves risk unknown rather than calling it low.
Fallback periods are 20:00–23:00 and 03:00–06:00.
They do not necessarily match real night and dawn.
Recognised service errors do not prevent preparation of the sky list.
`--offline` always allows work without requesting weather online.
The [weather guide](METEO.en.md) explains the checks.

### Protect files with ECC-A

A **report** is the file containing your sky list.
An **input** is a file the software reads to do its work.
Do not save a report over an input.

![Create a new report or replace an older one without touching photos](images/exports-proteges-ecc-a.svg)

This diagram explains choices. It shows no real photo or screenshot.
It separates new reports, deliberate replacement, and protected inputs or photos.

1. Store reports in `local` on the computer, as in the example below.
2. Give TXT and PDF different names, such as `soiree.txt` and `soiree.pdf`.
3. If a report already exists, choose a new name to keep both evenings.
4. Before deliberate replacement, check filenames with someone who understands files.
5. Add `--overwrite` only when you want to replace those older reports.

Do not use a catalogue or settings filename as an output.
New names could be `soiree-2.txt` and `soiree-2.pdf`.
`--overwrite` allows replacement. It does not protect a personal document mistakenly chosen as a report.
The software prepares each report beside its destination before publishing it.
If preparation fails, it keeps the older file.
TXT and PDF are published separately: one can succeed while the other fails.
Even with `--overwrite`, declared inputs and photos in the protected Seestar folder are never replaced.
Keep outputs on the computer, outside the USB disk.
The [complete rules](EXPORTS.en.md) give further details.

GNU Astrolist prepares a list of objects to observe in the sky.
A **catalogue** is a list of names and positions. Messier, Caldwell, and NGC are three such lists.
One object can have two names, such as M31 and NGC224.
The program puts them on one row when it knows they identify the same object.

![Three steps to prepare your evening](images/premiers-pas.svg)

This explanatory diagram shows no personal photo.
Its steps are opening the project, choosing lists and photo folder, then reading the report.

### 1. Open the project folder

If needed, follow [installation instructions](../INSTALL.en.md) with someone who knows how to install software.
The next steps use PowerShell, a window where you can paste commands.

1. Open PowerShell in the project folder on the computer.
2. Check that this is not the photo disk.
3. Create the report folder:

   ```powershell
   New-Item -ItemType Directory -Force local
   ```

If the window shows `E:\MyWorks`, stop. Open the correct folder instead.
We create no folder on the photo disk.
Expected result: `local` exists on the computer. It is not the Seestar disk.
All reports must stay on the computer, outside the photo disk.

### 2. Choose lists and photo folder

The command below is an example for Laval.
Its date is an example, not a request to use that exact evening.

1. Replace `2026-08-15` with your date in year-month-day form.
2. If you observe elsewhere, change latitude and longitude with someone who knows your site.
3. Adapt the photo path if your disk has a different letter.
4. Run the adapted command:

   ```powershell
   .venv\Scripts\python -m gnu_astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects messier caldwell ngc --offline --max-magnitude 8 --limit 20 --seestar-path "E:\MyWorks" --output-txt local/soiree.txt --output-pdf local/soiree.pdf
   ```

`21:00-02:00` means 21:00 until 02:00 the next day.
The **time zone** identifies local time.
Useful command parts:

| Command part | Meaning |
| --- | --- |
| `--objects messier caldwell ngc` | Use all three lists together. |
| `--seestar-path "E:\MyWorks"` | Check this photo folder. Change the path if your disk has another letter. |
| `--offline` | Work without requesting weather online. |
| `--limit 20` | Display at most 20 rows. |
| `--max-magnitude 8` | Keep objects meeting this published brightness limit. Smaller numbers mean brighter objects. |
| `--az-min 15 --az-max 180` | Choose sky directions to search. |
| `--min-altitude 20` | Avoid objects too close to the horizon. |
| `--max-altitude 80` | Set an 80° search ceiling. |
| `--output-pdf local/soiree.pdf` | Store the PDF report on the computer. |

With a brightness limit, an object missing that value is excluded.
To retain all objects, remove `--max-magnitude 8`.
To remove the variable-star limit too, use `--all-magnitudes`.
The program checks Seestar filenames and file sizes.
It changes no photo and writes no report to that disk.
Do not replace `local/soiree.pdf` with an output path on the photo disk.
If the disk is disconnected, the program shows an error.

1. Check the cable.
2. Check the path.
3. Retry the command.

To work without that disk, remove `--seestar-path "E:\MyWorks"` from the command.

### Choose a maximum altitude

![Explanatory diagram: search between 20 and 80 degrees](images/plafond-hauteur.svg)

The **zenith** is the point directly overhead. Its altitude is 90°.
Some telescopes have difficulty pointing there.
Choose a ceiling suited to your instrument; 80° is an example.
The synthetic diagram shows a lower boundary of 20°, an upper boundary of 80°, and their centre at 50°.

1. Keep a lower limit, for example `--min-altitude 20`.
2. Add `--max-altitude 80`.
3. Read `Champ de vision` (“field of view”) in the result.

The zone now runs from 20° to 80°. TXT and PDF show the same limits.
Without this option, the ceiling stays at 90°.
Copy this example without a photo disk or weather request:

```powershell
.venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-22:00 --lat 45 --lon 0 --az-min 0 --az-max 360 --min-altitude 20 --max-altitude 80 --objects messier --offline --limit 20
```

Change date and site for your evening.
Do not add `--alt-center` with this new ceiling. That advanced setting would move the field.
An object can enter the zone, then leave it.
Being listed does not mean staying below 80° throughout a photograph.
The program controls no telescope and touches no photos.

### 3. Read the result

1. Read the result in the window.
2. Find `soiree.txt` and `soiree.pdf` in `local`.
3. Open the PDF to read the formatted report.

| French Seestar column | How to read it |
| --- | --- |
| Fait (empilé) | An image combining several exposures was found. |
| Brutes seules | Individual exposures were found, but no combined image. |
| Brutes (incomplet) | Exposures were found, but part of the folder could not be read. |
| Non trouvé | No recognised image was found for this name. |
| Indéterminé | The program could not check everything, so it cannot answer. |

`Non trouvé` does not mean “never photographed”. Another name or storage location can escape the search.
`Fait` does not mean the image succeeded: you still need to inspect it.
Detailed examples below are invented for tests or clearly identified as trials.

## Add artificial satellites and debris

An **artificial satellite** is an object built and sent into space.
**Debris** can be a detached piece. An old rocket stage is also an object that can be tracked.
They move quickly across our sky.

![Identity, description, UN register, and calculated path](images/satellites-identites.svg)

This explanatory diagram shows no real administrative record.
It separates international identity, SATCAT description, UN registration, and orbital calculation.

### 1. Choose objects

1. In the computer's project folder, create `local` as at the start of this guide.
2. Copy this Laval example:

   ```powershell
   .venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-21:20 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects satellites debris --satellite-step-seconds 5 --offline --limit 5 --output-txt local/satellites.txt --output-pdf local/satellites.pdf
   ```

`satellites` requests payloads. `debris` adds pieces and rocket bodies.
The program contains an initial selection, not every object worldwide.
You can combine these lists with Messier or comets.

### 2. Understand names and passages

**COSPAR** gives an international identifier to a launched piece.
**SATCAT/NORAD** gives it a number and description.
The **UN register** keeps registration information. These are different roles.
Recent orbital numbers are needed to find the object's place in the sky.
The program uses them with a method called **SGP4**.
In this example, it checks every five seconds.
A time cell states when the retained position was calculated. It does not guarantee a continuous passage.
If numbers are too old, the program excludes them and reports this.

### 3. Understand whether you might see it

#### Read its direction at the stated time

![Explanatory diagram with synthetic coordinates](images/satellite-position.svg)

1. Read **Instant position (local)**, the time in your selected time zone.
2. Read **Azimut à cet instant**, the direction at that time.
3. Read **Hauteur à cet instant**, the angle above the horizon at that time.
4. For the invented diagram example at **18:33:10**, look southwest at azimuth **231.46°**, altitude **62.72°**.
5. Use these numbers to prepare framing.

Azimuth is 0° north, 90° east, 180° south, and 270° west.
Altitude is 0° at the horizon and 90° directly overhead.
The diagram's values are synthetic, not a real passage prediction.
The satellite moves quickly. The program neither tracks it with your telescope nor guarantees a photograph.
These coordinates appear on screen and in text/PDF files.
The displayed point is the highest calculated point that meets your settings.
If your ceiling is 80°, a higher point will not be chosen.
A dash means the coordinate is unavailable.

An object can cross the field while in Earth's shadow!
Add `--satellite-optical-only` to retain sunlit instants when the Sun is low enough at your site.
Its brightness remains unknown. Visibility is not guaranteed.
To retain objects with missing brightness, remove any `--max-magnitude` setting.

1. To seek a newer copy at startup, remove `--offline`.
2. Add `--update-catalogs if-stale --catalog-age satellites=6`.

The provider limits request frequency. An error can require a pause; do not retry in a loop.
New lists stay on the computer.

### 4. Understand registration and older photos

The UN register does not give tonight's satellite position.
No real excerpt is supplied with the program.
Someone with an authorised excerpt can prepare the local file described in the [guide](SATELLITES.en.md).
Without data, the program reports unknown status. That does not mean the object is unregistered.
For Seestar, `NORAD25544` or `1998-067A` is precise.
A bare number or shared name is insufficient.
The photo disk stays read-only. Reports go in `local` on the computer.

## Choose when to refresh lists

Sky lists change. Numbers describing comet paths are particularly important.
You can ask the program to check their age at each launch.

![Check lists at startup using your chosen delays](images/catalogues-mise-a-jour.svg)

This explanatory diagram shows no private data.
It shows a startup age check, a validated new copy when needed, and the older valid copy after a failure.

1. Add `--update-catalogs if-stale` to your usual command.
2. For comets, add `--catalog-age comets=24` to choose 24 hours.
3. For Bayer stars, optionally add `--catalog-age bayer=720` to choose 720 hours, or 30 days.
4. To allow Internet access, remove `--offline`.
5. Read the report notes.

`if-stale` means “request a new list only if my copy is too old”.
Settings work for all offered catalogues.
To stay offline, keep `--offline`. No new list is downloaded, even with `force`.
Notes explain whether a recent copy existed, a new copy passed checks, or the older copy was retained.
Checks happen only at startup. They do not continue after the program closes.
New lists go in `local/catalog-cache` on the computer, never in the Seestar photo folder.
An Internet failure must not replace a good copy with a broken file.
With someone who knows settings files, prepare a configuration to avoid retyping everything.
The [update guide](CATALOG_UPDATES.en.md) gives an example and explains each source's delays.

## Add comets

A **comet** is a small world that can release gas and dust near the Sun.
It moves among the stars. Its brightness can change greatly.

![Keep MPC paths separate from dated CBAT observations](images/cometes-sources.svg)

This diagram explains source roles. It shows no real measurement.
MPC supports predicted motion; CBAT/ICQ adds separate observations with their own dates and sources.

### 1. Request the comet list

1. In the computer's project folder, create `local` as at the start of this guide.
2. Copy this Laval example:

   ```powershell
   .venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects comets --max-magnitude 18 --offline --limit 20 --output-txt local/cometes.txt --output-pdf local/cometes.pdf
   ```

To mix lists, use, for example, `--objects comets asteroids messier`.
To request newer orbits at startup, remove `--offline`.
Then add `--update-catalogs if-stale --catalog-age comets=24`.

### 2. Read the result

The **MPC** supplies numbers describing the path.
The program calculates position and brightness for small moments throughout the evening.
**≈** means “approximately”. A comet's **total** brightness is not a measurement in the stars' V band.
The report states this distinction.
Some orbits are too old or lack an epoch, their reference date.
They are not used. The report gives the excluded count.
A recent download alone does not make old numbers reliable.

### 3. Understand the CBAT supplement

The **CBAT** publishes astronomical announcements and links to ICQ brightness observations.
An observation states what was seen **on a specific date**.
It is not automatically true tonight.
The site could not be read during this work. No real CBAT measurement is therefore supplied.
Someone with an authorised excerpt can prepare a local file and add `--cbat-file local/cbat.csv`.
The [comet guide](COMETS.en.md) describes its format.
The measurement appears beside the prediction, with its date and source. The two are not mixed.
For Seestar, use a full identifier such as `161P` or `C_2023_A3`.
`ATLAS` alone is insufficient: several comets share that name.
The photo disk stays read-only. Reports remain in `local`.

## Search for asteroids: a moving list

An **asteroid** is a small world orbiting the Sun.
It changes position among the stars, so its place must be recalculated during the evening.

![Asteroids move through the chosen field](images/asteroides.svg)

This is an explanatory drawing, not a real sky map.
It shows positions being recalculated as an asteroid moves through the field.

### 1. Choose the list

The program contains the first 1,000 numbered asteroids.
Number 1 is Ceres; number 4 is Vesta. These are not all known asteroids.

1. Open the project folder on the computer.
2. Create `local` as at the start of this tutorial.
3. Copy this command:

   ```powershell
   .venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects asteroids --max-magnitude 10 --offline --limit 20 --output-txt local/asteroides.txt --output-pdf local/asteroides.pdf
   ```

This evening is an example for Laval.
Directions `0` to `360` mean “all around us”.
To restore your usual field, use your own directions.
To add Messier objects, use `--objects asteroids messier`.

### 2. Read brightness and time

**Magnitude** is a number describing brightness. A smaller number means brighter.
**≈** means “approximately”: brightness is estimated.
The **Instant V estimée (local)** column gives the time associated with that estimate.
The program retains an object only if it is bright enough while inside the chosen sky region.
Seasonal-date cells remain empty for these objects. This calculation is not yet offered for asteroids.
An empty rise/set cell means no crossing was found in the requested hours.

### 3. Keep elements current

**Orbital elements** are numbers describing the path. They age.
With the supplied copy, choose an evening between June 2025 and early June 2027, avoiding boundary days.
If newer elements are requested, someone familiar with catalogues can prepare a local JPL file.
Then add `--asteroids-file local/orbites-sbdb.json`.
The [detailed guide](ASTEROIDS.en.md) explains the format and exact dates.
Calculations remain approximate.
For precise telescope pointing, also check the position in JPL Horizons with someone who knows that service.
To search older photos, add `--seestar-path "E:\MyWorks"`.
**MPC4** means Vesta. **M4** is a different object in the Messier catalogue!
The photo disk stays read-only. Reports remain in `local` on the computer.

## Choose Bayer and Flamsteed names

![Vega with its two labels](images/bayer-flamsteed.svg)

A star can have several names.
**Bayer** uses, among other things, a Greek letter: `α Lyr` is read “alpha in Lyra”.
**Flamsteed** uses a number: the same star is also `3 Lyr`.
Its common name is Vega. `Lyr` is a short code for the constellation Lyra, a sky region.
You do not need to type Greek letters. The program writes them for you.
HYG is the reference list used for these stars.
The diagram explains these two labels for one star. It is not a Seestar photograph.

1. In the project installed on your computer, copy this command:

   ```powershell
   .venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 20 --objects bayer flamsteed --offline --limit 3
   ```

2. Change the example date and Laval location for your evening.

For one list, replace `bayer flamsteed` with `bayer` or `flamsteed`.
You can also add `messier` or `ngc` after `--objects`.
Both labels of one HYG record are combined, without counting that record twice.
In this recorded real local trial, 1,414 records crossed the chosen field:

| Report label | Common name | Reference brightness |
| --- | --- | --- |
| α Lyr / 3 Lyr | Vega | 0.03 |
| α Aur / 13 Aur | Capella | 0.08 |
| α Ori / 58 Ori | Betelgeuse | 0.45 |

These numbers come from a reference list, not measurements of tonight's sky.
Some stars vary in brightness. The image above is an explanatory drawing, not a Seestar photograph.
With `--seestar-path`, the program recognises `Alp Lyr`, `alpha Lyr`, `α Lyr`, `3 Lyr`, and HYG's exact common name.
For nearby stars sharing a label, a photo with only that name gives `Indéterminé (nom partagé)`.
This means “undetermined: shared name”. The program does not guess which star was photographed.
Disk protection is unchanged: no photo is modified.

### Details for checking the work

The plan was committed before code (`691f039`), then extended for Greek fonts (`d5c94af`).
The HYG source is kept locally with its hash, an integrity fingerprint.
Both catalogues are generated offline from that copy.
The Vera font did not preserve Greek PDF names. DejaVu Sans and its licence are now bundled.
Tests check these letters in text extracted from the PDF.
Historical local validation recorded 102 passing tests, one symbolic-link test skipped for lack of permission, and thirteen IERS warnings.
Software archives and an installation outside the source tree were checked.
The example report was generated without opening the real Seestar disk.
Astronomical warnings are not hidden. Reference data do not become observations.

## Further details: operation and validation history

The following sections retain details for checking the work and improving the program.
Recorded counts and results are historical. This translation does not claim new test runs or new remote checks.

### Prepare a fresh copy for automated tests

Tests use fake photos in a temporary project folder.
On a fresh copy, the containing folder does not exist yet.
Preparation therefore creates `.pytest_cache`, then runs tests in `.pytest_cache/ci-tmp`.
This is like preparing an empty box before storing game cards.
The box stays in the project. The real photo disk stays read-only.
This was corrected after a GitHub trial on a fresh copy.
A long folder path can also split a sentence across two PDF lines.
The PDF test allows that line wrapping while still checking displayed words and statuses.

## Mark existing Seestar acquisitions

![Read-only Seestar diagram](images/seestar-lecture-seule.svg)

The diagram and filename examples below are synthetic.
They show names and metadata flowing from a read-only source to reports stored on the computer.
The plan was recorded in commit `a52ad62` before this option was developed.

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects messier ngc --offline --max-magnitude 8 --limit 20 --seestar-path "E:\MyWorks" --output-txt local/soiree.txt --output-pdf local/soiree.pdf
```

Create `local/` on the project disk first.
The software rejects exports to protected archives, even through a relative path or resolved link.
The temporary PDF stays beside its authorised output destination.
In the synthetic test scenario:

| Synthetic acquisition | Report row | Expected status |
| --- | --- | --- |
| `Stacked_20_M 31_10.0s_LP_20260815-210000.fit` | M31 / NGC224 | Fait (empilé) |
| `Light_NGC 869_10.0s_LP_20260815-210000.fit` | NGC869 | Brutes seules |
| No recognised file | NGC884 | Non trouvé |
| Unreadable folder without found evidence | Affected object | Indéterminé |

Tests check matching statuses on screen, in TXT, and in PDF-extracted text.
Personal filenames are not added to the repository.
An authorised manual trial scanned the real MyWorks using names and metadata only.
Its reports remain in Git-ignored `local/`.
That trial created no cache or output on the Seestar disk.
The [Seestar documentation](SEESTAR.en.md) describes recognised filename patterns, aliases, and limits.
Status does not validate acquisition quality.
Historical local validation recorded 89 passing tests, one symbolic-link creation test skipped for Windows permissions, and ten IERS warnings.
Junction behaviour was tested separately through Windows attributes.
Software archives and an installation outside the source tree were checked.
Distributions contain no personal acquisition data.

## Combine several catalogues in one command

![Multiple-catalogue selection diagram](images/multiple-catalogues.svg)

This diagram describes the procedure and bundled data counts. It is not a screenshot.
It shows explicit designation grouping before brightness filtering, geometry, sorting, and report display.
The plan was recorded in commit `02b5c55` before development.

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects messier caldwell ngc --offline --max-magnitude 8 --limit 3
```

This recorded real local run found **80 entries**, with three rows displayed:

| Object and aliases | V magnitude | Retained value's source |
| --- | --- | --- |
| M45 | 1.2 | OpenNGC |
| M31 / NGC224 | 3.44 | SIMBAD |
| NGC869 | 3.7 | OpenNGC |

Before brightness filtering and geometric selection, 8,317 Messier/Caldwell/NGC records become 8,115 by grouping identical designations.
Values from the priority record are kept.
Missing values are not silently filled from another record.
This choice happens before magnitude filtering.
Groups and components remain distinct. GCVS is not position-matched to deep-sky objects.
To include variable stars, add `variable_stars` after `--objects`.
Without an explicit filter, only variables retain a maximum-brightness V limit of 8.
To remove that limit too, use `--all-magnitudes`.
The report header describes the limit actually used for each catalogue.
`--objects messier --objects ngc` produces the same selection as `--objects messier ngc`.
TXT/PDF exports display the same names and aliases.
Historical validation recorded 75 passing tests, eight IERS warnings, and successful Ruff, structure, and distribution checks.
The installed package was tried outside the source folder without a network connection.
Astronomical precision warnings remain visible. These tests do not validate source measurements.

## Use the New General Catalogue

![Local NGC catalogue selection diagram](images/ngc-selection.svg)

This diagram explains the real counts of the pinned OpenNGC copy.
It is neither a screenshot nor a sky observation.
It shows the local source being selected into usable NGC entries and report output.
Commit `3651c6e` recorded the NGC plan before development.

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects ngc --offline --limit 3
```

For known V magnitudes ≤ 8 only, add `--max-magnitude 8`.
For sources, add `--details`.
After creating `local/`, add `--output-txt local/ngc.txt --output-pdf local/ngc.pdf` to export.
NGC is larger than Messier.
`--limit` reduces output, but all candidates are calculated before this final display filter.
The 8,098 entries include subcomponents.
They do not represent 8,098 historical numbers or independent physical objects.
A group and its members can coexist.
The [NGC notice](../src/gnu_astrolist/data/NGC_SOURCE.md) documents these conventions.
Reconstruction uses only the available local OpenNGC file, with its expected hash.

Recorded real result of the command above, without a magnitude limit: **1,975 entries found**, three displayed.

| Object | OpenNGC type | Constellation | OpenNGC V magnitude |
| --- | --- | --- | --- |
| NGC224 | G | And | 3.44 |
| NGC869 | OCl | Per | 3.7 |
| NGC884 | OCl | Per | 3.8 |

These rows came from a real local run with the bundled catalogue.
They are neither observations nor independent photometric validation.
Photometry is the measurement of brightness.
An IERS warning precedes the table when available tables do not cover calculated dates with the desired precision.
Historical NGC validation recorded **65 passing tests** on Windows/Python 3.13.6, plus successful Ruff, structure, and distribution checks.
Five IERS warnings remained visible.
The package was installed without downloads using `pip install --no-index --no-deps` in the existing verification environment.
Its 8,098 entries and NGC command were checked outside the source folder.
At this historical stage, the work was not published on GitHub and remote CI had not run.

## Pre-merge fix: a test independent of execution order

The first CI passed under Python 3.13 and for distributions.
CI means automated checks run during integration.
However, the Caldwell sorting test failed under Python 3.10 on Windows and Linux with IERSRangeError.
Seasonal calculations use dates outside the bundled tables' coverage.
The test now temporarily sets offline IERS settings and warning policy, then restores previous values.
Selection and sorting assertions are unchanged. No astronomical result is changed.
The [local validation diagram](images/validation-locale.svg) also applies to this fix.
It shows a plan in `2f0c0bd`, an isolated test, the local suite, then CI before merging.
The user then authorised publication and merging.
The local restriction below records the preceding work package.

```powershell
.venv\Scripts\python -m pytest tests/test_caldwell.py::test_visibility_sorts_unknown_magnitude_after_known_values
```

![Local Caldwell path diagram](images/caldwell-parcours.svg)

This image is an explanatory diagram, not a screenshot or measurement.
It follows Caldwell data through an optional V filter, field selection, sorting, and the three report formats.
After [installation](../INSTALL.en.md), this command uses public Laval example coordinates without weather requests or IERS updates:

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects caldwell --offline --limit 10
```

The report identifies Caldwell, offline weather unavailability, lunar conventions, and objects crossing the field.
To inspect size and magnitude sources, add `--details`.
Sizes use arcminutes, one sixtieth of a degree. Magnitude uses the V band, a visible-light measurement band.
Recorded result with `--limit 3`, using the wheel installed in a fresh environment: 35 objects found, three displayed.
A **wheel** is an installable Python package archive.

| Object | Type | Constellation | OpenNGC size | OpenNGC V |
| --- | --- | --- | --- | --- |
| C28 | OCl | And | 39′ | 5.7 |
| C13 | OCl | Cas | 7.8′ | 6.4 |
| C16 | OCl | Lac | 15′ | 6.4 |

The flow is:

```text
109 public entries → optional V filter → field and time interval
                   → V sorting (missing values last) → terminal / TXT / PDF
```

`--max-magnitude 8` keeps only known V magnitudes ≤ 8.
Without it, objects lacking V remain selectable and show `non disponible` (“unavailable”).
This does not predict naked-eye visibility.

1. Create a `local/` folder for your outputs.
2. Add `--output-txt local/soiree.txt --output-pdf local/soiree.pdf` to the command.

The parent folder must already exist.
These reports contain observing coordinates. Keep them local; do not attach them to a contribution.
Commands above are reproducible examples, without fabricated screenshots.
The check scope is described in [validation](VALIDATION.en.md).
The real pinned-source check reconstructed the catalogue with the bundled file's SHA-256 hash:
`67bfe8703796713e47a975454848dc55fcaba3e5a1aa1b2be6a005b131fbac90`.
This checks reproducibility of the transformation. It does not certify source photometric accuracy.

## Finish a work package in the local copy only

![Local validation cycle diagram](images/validation-locale.svg)

This explanatory diagram connects the saved plan, local checks, recorded results, and local commits.
Planning commit `f737e4d` recorded roadmap substeps before finalisation.
Caldwell changes already existed before this plan. The commit does not claim to precede them.
This work reviewed the feature, added two versioned diagrams, and recorded illustration/local-work rules in AGENTS.md.
The manifest includes SVG files so illustrations remain in the source archive.
An **SVG** is a scalable drawing file. A **manifest** lists files for packaging.
Checks used already installed tools, without downloading:

```powershell
.venv\Scripts\python -m pytest
.venv\Scripts\python -m ruff check .
.venv\Scripts\python scripts/check_repository.py
.venv\Scripts\python -m build --no-isolation
.venv\Scripts\python scripts/check_distribution.py
git diff --check
git status --short --branch
```

`--no-isolation` reuses installed tools.
If a build dependency is missing, building fails instead of preparing a new network environment.
Results are recorded in [validation](VALIDATION.en.md).
Commits stayed local. GitHub operations and remote CI were deferred during this work package.

### Results of that finalisation

All 61 tests passed, as did Ruff, local-link checks, and distribution checks.
SVG files were included in the source archive.
Four IERS warnings remained known limits of the tested astronomical cases.
The first build without isolation failed because `setuptools` was missing.
Version 84.2.1 was found in the local cache, copied under `local/build-tools/`, then installed with `pip install --no-index --no-deps`.
Rebuilding then succeeded without downloading.
Git ignores `local/`. It is not included in distributed archives.

### Commits and local review

| Commit | Recorded result |
| --- | --- |
| `f737e4d` | Plan and substeps before finalisation |
| `8015cc8` | Caldwell catalogue, provenance, and tests |
| `f308106` | Open-source framework and illustrated tutorial |

After these commits, `git status --short --branch` showed no changes on `feat/caldwell-catalog`.
That documentary closure recorded the check.
No push, remote PR, merge, or GitHub setting change occurred during that finalisation.
Weather archive design remained the next proposed roadmap package, without implementation added in this work.

## ECC-E — Checks before sharing

![Explanatory diagram of quality checks](images/qualite-ecc-e.svg)

This diagram shows tests and quality checks before sharing a change.

1. Run tests. A test checks behaviour with an example.
2. Read errors. They help locate what needs repair.
3. Wait for checks to pass before sharing the change.

**Coverage** shows the parts reached by tests. A high number does not prove everything is correct.
The [quality guide](QUALITE.en.md) is for developers.

## ECC-G — One result record for reports

![Explanatory diagram of service and output formats](images/ecc-g-application.svg)

This diagram shows one service result feeding screen, text, and PDF output.

1. Choose your evening with the usual command.
2. Let the program prepare one result record.
3. Read matching results on screen, in text, or in PDF.

IERS supplies numbers useful for locating Earth.
Temporary settings are restored at the end. You have no new option to learn.
Developer details are in the [application guide](APPLICATION.en.md).

## ECC-H — Compare calculations

![Explanatory comparison diagram](images/ecc-h-reference.svg)

This diagram shows two calculation paths using the same satellite input, then a comparison of their results.

1. Take the same starting data for a satellite.
2. Calculate through two different paths.
3. Compare the resulting directions.

A difference that is too large fails the test.
These numbers are calculations, not photos or observations.
A satellite calculated inside the field can remain invisible.
The [reference guide](SCIENCE_SATELLITE_REFERENCES.en.md) explains limits.
[Performance measurements](PERFORMANCES.en.md) also record time for synthetic examples, without scanning your Seestar disk.

## ECC-I — Share without sharing personal information

![Explanatory good-practice diagram](images/pratiques-ecc-i.svg)

This diagram connects beginner guidance, source attribution, and reports kept in local storage.

1. Read the getting-started guide. Technical details come later.
2. Check sources. They explain where catalogues come from.
3. Keep reports in `local/`. They can contain your site and times.

A **licence** explains how authors' work may be used.
An older published file can remain in history even after removal today.
Ask for help before sharing personal information.

## ECC-F — Organise catalogue copies

![Explanatory cache and lock diagram](images/cache-ecc-f.svg)

A **cache** is a folder of copies. Your Seestar photos are elsewhere.
A **lock** makes competing updates wait instead of working at the same time.
The diagram separates the protected source, coordinated cache operations, and explicit removal of old cache copies.

1. Finish commands using the cache.
2. Request a simulation:

   ```powershell
   gnu-astrolist-cache --cache-dir local/catalog-cache --keep 2
   ```

3. Read `KEEP`: retain this copy.
4. Read `WOULD REMOVE`: this copy would be removed.
5. Ask an adult for help before adding `--apply`.

That option really removes old local cache copies. It is never for photos.
The program keeps at least one valid copy. See the [cache guide](CACHE.en.md).

### Choose a supported Python version

1. Use Python **3.11 or newer**.
2. If you have Python 3.10, ask for help updating it.
3. Recreate the local toolbox with the correct version list.

Tests cover 3.11 and 3.13.
This change allows tool security fixes to be used. Your Seestar photos do not change.

## Bring verified versions together

![Explanatory ECC verification path](images/parcours-ecc.svg)

A **merge** brings two software versions together. It does not change your photos.
The diagram shows a step followed by checks and recorded completion.

1. Check tests. All checks must be green.
2. Bring versions together in order: nº 10, then nº 11, then nº 12.
3. Check `main` tests again. This is the main project version.

These are the historical integration steps, not authorisation for new remote operations.
Merge details remain in the roadmap's technical history.

## Understand a version number

![Explanatory diagram of version numbers by change type](images/versionnage.svg)

A **version** is like an edition of the software. Its number helps explain what it contains.
The synthetic diagram separates fixes, compatible additions, and incompatible changes.

1. For a fixed **bug**, an error, 0.11.0 can become 0.11.1.
2. For a compatible **improvement** or **new feature**, it can become 0.12.0.
3. For a **breaking change** requiring old commands to be adapted, it can become 1.0.0.
4. Read the number proposed from the described changes.

Viewing that proposal publishes nothing. The maintainer checks it, then prepares the release.
An **issue** is a report to investigate. It might not be a bug.
Closing that issue does not change the version number.
Developer commands are in the [versioning guide](VERSIONNAGE.en.md).
