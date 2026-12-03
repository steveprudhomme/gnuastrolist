# GNU Astrolist writing charter

[Version française](README.md)

## Required rules and current status

This charter defines the writing rules now required in the project.
It covers texts for users and contributors.
It does not prove that existing content already meets every rule.
The original corpus is revised and translated; the [inventory](migration.json) records completed checks and remaining reviews.
The software currently presents a French interface.
This charter does not mean that an English interface is already available.

## Texts covered

Apply the charter to README files, the manual, tutorials, and technical guides.
Include release notes, GitHub forms, and troubleshooting texts.
Include command help, error messages, and screen, TXT, and PDF reports.
Original licences, quotations from standards, and identifiers keep their exact text.
Add a separate plain explanation when readers need specialist knowledge to understand them.

## Readers and vocabulary

Write general documentation for readers at the start of secondary school.
Keep the special tutorial path understandable from age 10.
Define each technical term at its first use in the relevant path.
Use the same word for the same concept or command.
Copy the exact labels that readers see in the interface.
Do not translate command names, actual options, or Python identifiers.
For example, keep `--max-altitude` in both languages.

## Sentences and steps

Prefer concrete verbs and the active voice.
Put the condition before the action that depends on it.
Aim for at most 20 words per procedural sentence and 25 per explanatory sentence.
These limits are project targets, not a readability certification.
Explain necessary exceptions during review.
Number the steps and give only one action per step.
State the prerequisites, then give a result that readers can check.
Keep long explanations outside the sequence of steps.

## French and English in the same change

Create or revise the French and English versions in the same change.
Keep the same examples, units, warnings, and expected results.
Check both paths with the same test case.
Translate explanations without changing the behaviour they describe.
Show current French messages exactly as they appear in the software.
In the English guide, explain those messages in English without inventing a translated interface.
Record pages that still lack a translation in the migration tracker.

## Parallel procedure example

Goal: find the option that limits object altitude.
Prerequisite: have a working GNU Astrolist installation.

1. In the project terminal, run `gnu-astrolist --help`.
2. Find the `--max-altitude` option in the displayed help.

Expected result: the help shows the `--max-altitude` option.
A value such as `80` represents an altitude ceiling of 80 degrees.
This example explains an option; it predicts no astronomical object.

## Accessibility by format

WCAG 2.2 Level AA is the target for formats to which its criteria apply.
Add Level AAA criterion 3.1.5 for reading level.
This choice does not constitute a claim of overall Level AAA conformance.
Give each complex passage a plain explanation or a diagram described in text.
Use descriptive headings and links that explain their destination.
For HTML, check keyboard use, contrast, and reading on a narrow screen, among other relevant criteria.
For PDF, assess structure, reading order, and image alternatives, among other relevant criteria.
For terminal and TXT output, check order, line wrapping, and independence from colour, among other relevant criteria.
Document available checks, their results, and the limits of each format.
Do not declare a PDF accessible merely because its text is selectable.

## Images, examples, and data

Keep useful images in the project's versioned files.
Provide alternative text and a textual description for each useful diagram.
Clearly identify synthetic examples and diagrams.
Never fabricate a photograph, screenshot, measurement, or astronomical value.
Use only synthetic archives for Seestar examples and illustrations.
Real Seestar storage remains a strictly read-only source.
Preserve data sources, dates, licences, and reconstruction methods.
Show unknown values and estimation limits without hiding them.

## Manual organisation and validation

Follow Diátaxis: tutorials for learning, how-to guides for action, reference for checking, and explanation for understanding.
Add direct access to troubleshooting by observable symptom.
The current structure is still being migrated; no complete review is claimed as finished.
Ask a beginner to try each procedure.
Ask them to carry out the steps and explain the result in their own words.
Record the date, document, observed difficulties, and corrections without unnecessary personal data.
If this trial is missing, record it as work still to do.
Do not present an automated check as a trial with a reader.

## References and limits of their application

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): accessibility target, according to format.
- [Criterion 3.1.5: reading level](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html): suitable explanations for complex passages.
- [CAN-ASC-3.1:2025 — Plain language](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair): information that is easy to find, understand, and use.
- Simple French and Quebec school references: separate guides for choosing French vocabulary.
- [ASD-STE100, Issue 9](https://asd-ste100.org/STE_faq.html): English writing reference, without certification or reproduction of its dictionary.
- [Diátaxis](https://diataxis.fr/): four documentation needs, supplemented here with troubleshooting.
- [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html): target for reviewing user manual content.
- [GNU Rebuild The Sky guide](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md): inspiration for the adopted rules.

The formal ISO review remains open: the project does not have the full text of the standard.
This charter paraphrases project rules; it does not reproduce protected standards texts.
The supplied resource kit is an inventory of links, not a collection of standards publications.

## Tracking and related documents

The main README follows [progressive presentation](README_FORMAT.en.md).
It presents the mission, licence, and an example, then points to the manual.

The manual also uses [OASIS DITA 1.3](DITA.en.md).
Diátaxis organises reader needs. DITA structures the manual topics and maps.
The [manual publication workflow](../PUBLICATION.en.md) produces PDF, HTML5, man pages, and GNU Info from the same topics.
PDF2/FOP and HTML5 use DITA-OT. GNU Info uses Texinfo, without LaTeX.
The man pages use canonical DITA sources, followed by a roff export.
Do not edit generated files directly.
After Markdown guide changes, rebuild DITA topics and publication maps.
Source checking without rendering tools does not prove success of the four outputs.
Record generation, inspection, and accessibility separately for each format and language.
Preserve earlier evidence as historical records.
Portable tools need explicit authorisation; no script installs them automatically.
Update both languages and their links in the same change.
Check files against the official grammars before claiming DITA validation.

- [French review checklist](REVIEW.md) and [English review checklist](REVIEW.en.md).
- [French sources](SOURCES.md) and [English sources](SOURCES.en.md).
- [French migration tracker](MIGRATION.md) and [English migration tracker](MIGRATION.en.md).

Record gaps and missing reader trials in the tracker before declaring a path verified.
