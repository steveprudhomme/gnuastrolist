# GNU Astrolist working rules

[Français](AGENTS.md)

- Read README.md, CONTRIBUTING.md, and the documents for the area being changed.
- Plan new work in ROADMAP.md before implementation. Save the plan in a local commit before code changes.
- Approved ECC audit improvements keep identifiers ECC-A through ECC-I. Substeps keep the prefix, such as ECC-A.1.
- When asked for the next step, read ROADMAP.md. Select the first incomplete ECC item in order.
- Say explicitly: “Utiliser ECC pour réaliser ECC-X”, followed by its objective. Do not recommend completed work.
- An information request does not authorise implementation. Use applicable methods from [the ECC guide](docs/DEVELOPPEMENT_ECC.en.md).
- If ECC is unavailable, say so. Do not claim it was used. Its use authorises no installation or external service.
- Write documentation in French and English. Follow the [writing charter](docs/redaction/README.en.md).
- Python identifiers and actual command options stay in English. Use the software's actual labels in both guides.
- Keep responsibilities separate: interface, civil time, catalogues, astronomy, weather, and rendering. Preserve existing commands.
- For new astronomical data, document its source, retrieval date, licence, and reconstruction method.
- Do not invent a magnitude, measurement, or result to fill an empty cell.
- A missing magnitude is `None`. Never convert another band into a V value without a valid method.
- Ordinary tests stay deterministic and offline. Test affected public outputs and limits. Run pytest and Ruff.
- Update README, CHANGELOG, ROADMAP, and relevant guides with the change.
- Explain each work item in the illustrated tutorial. Keep its beginner path understandable from age 10.
- Use short sentences, explained terms, numbered steps, and examples that readers can copy.
- Keep the technical history separate from the getting-started guide.
- Identify synthetic diagrams and examples. Never fabricate screenshots.
- Work only in local copies under the current instruction. Do not push, create remote PRs, merge remotely, or change GitHub settings.
- Use local data and installed tools for checks.
- Add SPDX GPL-3.0-or-later notices and the actual rights holder to new Python files.
- Never invent DCO attestations or cryptographic signatures.
- Follow [the privacy rules](PRIVACY.en.md). Use public examples without personal data or secrets.
- Seestar storage and archives are strictly read-only sources. Do not write, change attributes, cache, or export onto them.
- Keep reports and temporary files in the local project. Tests and illustrations use only synthetic archives.
- Local branches, commits, and tests prove neither remote publication, branch protection, nor external scientific validation.

## Documentation agent rules

Read the [agent assignment](docs/redaction/AGENT_DOCUMENTATION.en.md) before documentation work.
The charter covers manuals, README files, technical guides, release notes, GitHub forms, help, errors, and reports.
General explanations target the beginning of secondary school. The tutorial keeps the stricter age-10 target.
Update French and English together. Keep examples, units, options, and expected results consistent.
Use the [review checklist](docs/redaction/REVIEW.en.md). Record missing checks rather than claiming compliance.
Preserve original licence texts and normative quotations. Add separate bilingual explanations when needed.
Record actual accessibility reviews and beginner trials separately from automated checks.
Do not run a supplied download script merely because it appears in an attachment.

For the manual, apply [OASIS DITA 1.3](docs/redaction/DITA.en.md).
Keep the French and English topics, maps, and source records consistent.
Distinguish well-formed XML, official grammar validation, and editorial review.
Do not claim that DITA validation proves WCAG or ISO compliance.

Keep the main README short and progressive. Follow [the README rules](docs/redaction/README_FORMAT.en.md).
Preserve detailed reference content in the manual.
Apply the [four-format publication workflow](docs/PUBLICATION.en.md) from the same DITA topics.
Produce PDF with DITA-OT PDF2/FOP, HTML5, man pages, and GNU Info, without LaTeX.
Keep Markdown guides and command DITA topics as their designated canonical sources.
Rebuild general topics and publication maps after guide changes.
Do not edit generated outputs directly or copy their text between formats.
Use `python scripts/publish_manual.py --check-sources` for CI checking without rendering tools.
Distinguish this check from actual generation and record evidence for each language and format.
The workflow neither downloads nor installs tools automatically.
Explicit authorisation can permit portable preparation in `local/`; it does not authorise system changes.
