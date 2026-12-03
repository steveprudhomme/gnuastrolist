# Review a documentation change

[Français](REVIEW.md) · [Writing policy](README.en.md)

## Prepare the review

1. Choose one reader task.
2. State the expected result.
3. Find the French page and its English partner.
4. Compare their examples, commands, units, and limits.
5. Record each check in the change request.

Existing content remains tracked in the [migration plan](MIGRATION.en.md).
Never describe a missing translation as available.

## Check the content

- [ ] The title describes the task or topic.
- [ ] Each numbered step contains one action.
- [ ] The condition comes before the action.
- [ ] Procedure sentences aim for no more than 20 words.
- [ ] Explanatory sentences aim for no more than 25 words.
- [ ] Each technical term is explained on first use.
- [ ] The tutorial targets age 10; other explanations target the start of secondary school.
- [ ] Each complex passage has a plain explanation or a diagram described in text.
- [ ] Commands and labels match the software.
- [ ] French and English examples have the same expected result.
- [ ] Sources and result limits are stated.
- [ ] Licence texts and normative quotations remain unchanged.

A word count does not prove clarity. Commands, proper names, and quotations
can need an exception explained in the review.

## Check accessibility

- [ ] Headings follow a logical order.
- [ ] Each link states its destination or purpose.
- [ ] Each useful image has alternative text.
- [ ] The text also explains the essential information in each diagram.
- [ ] Colour is not the only way to convey information.
- [ ] Contrast is checked against the applicable criteria.
- [ ] Content remains readable on a narrow screen.
- [ ] Interactive commands and links work with a keyboard.
- [ ] The delivered format preserves reading order and content language.

For a PDF, also check tags, selectable text, and reading order.
A PDF produced by the software is not automatically accessible.
For the terminal, check help text, line wrapping, and errors.
If a criterion does not apply, explain why. Do not mark it as passed.

## Check the manual formats

- [ ] DITA maps reference the correct topics and languages.
- [ ] Identifiers, links, and image alternatives are checked.
- [ ] DITA exports match their canonical sources.
- [ ] The man pages are reconstructed from their DITA sources.
- [ ] Man options and examples match the current commands.
- [ ] Publication maps assemble general guides and commands in both languages.
- [ ] Local tool paths and versions are recorded, without automatic installation.
- [ ] `python scripts/publish_manual.py --check-sources` is checked separately from actual rendering.
- [ ] PDF2/FOP PDFs have been generated and inspected, with limits recorded.
- [ ] HTML5 outputs have checked links, navigation, and image alternatives.
- [ ] GNU Info outputs have a checked Top node, menus, hierarchy, and cross-references.
- [ ] Text descriptions of images remain usable in man and Info.
- [ ] All four formats preserve commands, examples, tables, and limits from the same sources.
- [ ] Each record identifies the language, format, tools, date, and checks actually performed.
- [ ] Earlier validations are not presented as evidence for the new workflow without LaTeX.
- [ ] OASIS grammar validation is kept separate from basic XML checking.

A topic change requires reconstruction of the affected formats.
Compilation or rendering does not replace accessibility checks.

## Test the procedure with readers

1. Give both versions of the same scenario to beginners who use the relevant languages.
2. Observe each attempt without explaining steps in place of the guide.
3. Ask the reader to describe the result in their own words.
4. Record difficulties without publishing the person's identity.
5. Correct passages that block the task.
6. Run the corrected scenario again.

Different readers can test each language. Keep the same example, units,
and expected result.

## Record evidence

State the date, pages, versions, and scenario checked.
Separate automated results, manual reviews, and beginner trials.
Use “not checked” when evidence is missing. This checklist certifies no standard.

From the project root, run the existing check:

```powershell
python scripts/check_repository.py
```

Expected output: `Structure, liens locaux et versions : OK`.
This check does not assess reading level, WCAG, or the STE dictionary.
