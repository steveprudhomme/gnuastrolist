# Structure the manual with DITA 1.3

[Version française](DITA.md)

## Project choice

DITA means Darwin Information Typing Architecture.
This OASIS standard structures XML topics and their assembly in maps.
GNU Astrolist uses DITA 1.3 Base Edition for a bilingual manual export.
Markdown files remain the canonical editorial sources.
The export can be rebuilt offline from the locked development environment.
That environment includes `markdown-it-py`; the generator performs no automatic installation.

## Generic topics and reader needs

The project uses only generic `topic` and `map` elements.
This choice keeps each guide complete without claiming to rewrite it as a specialised procedure.
The maps group 15 topics per language according to the four Diátaxis needs.
A fifth group gives access to troubleshooting by symptom.
Groups carry explicit `outputclass` attributes.
The short README introduces the project in the explanation group.
The detailed `GUIDE_UTILISATEUR.md` document and its translation join the reference group.
These attributes create no DITA `task`, `concept`, or `reference` specialisation.
French uses `xml:lang="fr-CA"`; English uses `xml:lang="en"`.

## Traceability and reconstruction

The manifest connects each topic to its Markdown source and SHA-256 hash.
It keeps hashes of referenced local resources and the parser version.
For UTF-8 `.md`, `.svg`, `.json`, `.py`, `.txt`, and `LICENSE` text, hashes use LF line endings.
Normalisation does not modify sources; CRLF copies produce the same export.
Other whitespace remains significant and binary files are not normalised.
Topic identifiers depend on the source name and language.
Section identifiers depend on headings and distinguish repeated headings.
A heading change can therefore change an anchor.
Links to an exported topic target the DITA file and its identifier.
Other local links keep their source target, outside the exported manual.
Images are not copied; their relative links retain the versioned resources.

1. Follow [the reconstruction steps](../dita/README.en.md).
2. Run `--check` mode after reconstruction.

Expected result: 30 topics consistent with their sources and maps.
Check mode compares the expected bytes without writing files.
It checks local links and identifiers; it does not check Internet destinations.

## Conversion and explicit refusals

The generator converts paragraphs, headings, commands, lists, tables, images, and links.
It preserves command text and image alternatives.
It uses `pre` for code blocks and `ph` for inline code.
Secondary heading levels are retained as metadata on flat sections.
Unsupported structures are rejected rather than removed.
The generator documentation specifies these limits.
A bilingual change must be followed by reconstruction of both languages.
Plain-language and accessibility rules still apply to the sources.

## Grammar validation and limits of evidence

DOCTYPE declarations name the official DITA 1.3 Base Topic and Base Map DTDs.
DTD validation must resolve these declarations to local OASIS grammars.
The generator does not load these DTDs or trigger downloads.
Its internal XML check verifies XML structure, identifiers, and generated references.
This check is not equivalent to grammar validation.
Grammar validation uses the OASIS RELAX NG schemas `basetopic.rng` and `basemap.rng`.
It covers 30 general topics and two general maps.
With four command topics and two command maps, the scope contains 38 XML files.
Evidence is recorded in the [record dated 3 December 2026](../dita/validation.json).
This record identifies checked files and results; it does not declare overall project conformance.
The lxml DTD trial reached the validator's entity amplification limit without establishing an XML defect.
No successful DTD validation is claimed.
Successful grammar validation proves neither suitable instructions nor scientific reliability.
It does not replace beginner trials or accessibility checks by format.
Formal ISO/IEC/IEEE 26514:2022 review remains separate and open.
Claim successful external validation only after it runs and its results are retained.

## Official references

- [OASIS DITA 1.3 — Base Edition](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base.html).
- [Official Base Edition grammars](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base-grammars.zip).
- [Bilingual writing charter](README.en.md).

The grammars retain their OASIS rights and notices.
This guide explains project choices without reproducing protected standards text.
