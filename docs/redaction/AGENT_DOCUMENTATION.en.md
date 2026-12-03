# Documentation agent assignment

[Français](AGENT_DOCUMENTATION.md) · [Writing policy](README.en.md)

## Scope

Apply the policy to all project text. This includes guides, technical rules,
release notes, and GitHub forms.
Application help, errors, and reports also follow the policy.

Keep Python identifiers, options, and filenames unchanged.
The beginner tutorial keeps its target of understanding from age 10.
Other explanations target the beginning of secondary school.

## Working method

1. Read the root rules and the bilingual writing policy.
2. Choose one task and its two language pages.
3. Check behaviour in the code or existing tests.
4. Plan the work in ROADMAP.md before changes.
5. Save the plan in a local commit.
6. Write both versions in the same change.
7. Describe each useful image in both languages.
8. Check commands with the same public or synthetic scenario.
9. Complete the [review checklist](REVIEW.en.md).
10. Update the migration inventory with available evidence.

Do not rewrite a licence or normative quotation to shorten its sentences.
Add a simple explanation in both languages instead.
Do not translate a displayed label as if the software already translated it.
An interface change needs its own plan, tests, and documentation.

## OASIS DITA 1.3 manual

Apply the [DITA 1.3 rules](DITA.en.md) to the French and English manual.
Maintain topics, maps, and reconstruction sources together.
Check identifiers, links, image alternatives, and both language paths.
Separate well-formed XML, official grammar validation, and editorial review.
DITA validation does not prove WCAG or ISO compliance.

Follow the [PDF, HTML5, man, and GNU Info publication workflow](../PUBLICATION.en.md).
PDF2/FOP and HTML5 use DITA-OT with Java 17 or newer.
GNU Info uses Texinfo and `texi2any --info`, without LaTeX.
Keep command DITA topics as the canonical sources for man pages.
After guide changes, rebuild general topics, then publication maps.
Do not copy text manually between formats or edit generated outputs.
The `--check-sources` check needs no rendering tools and proves no successful generation.
Record PDF, HTML5, man, and Info results separately for each language.
Keep earlier validations with their historical dates and scope.
For the main README, follow [progressive presentation](README_FORMAT.en.md).
Keep the complete reference in the manual and check links after moving content.

## Assignment report

Name changed pages and their language partners.
Describe the expected result, checks run, and remaining gaps.
Do not claim WCAG, STE, or ISO compliance without the required evidence.
Do not describe a simulation as a beginner trial.

Work stays local. This assignment authorises no download, purchase, service,
or push. The Seestar storage remains a read-only source.
