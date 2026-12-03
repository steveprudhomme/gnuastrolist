# Changes awaiting a release

[Version française](README.md)

A fragment is a small TOML file describing a change intended for a release.
TOML is a configuration file format.

1. Create a file with a unique lowercase name, for example `correction-export.toml`.
2. Describe the change in that file using the following template.

```toml
type = "bug"
summary = "Corriger le refus d'un export dans une situation documentée."
breaking = false
```

Expected result: the fragment describes a real change and can be checked by the versioning tool.
The template summary is a synthetic example, not an announced fix.
It means: fix an export refusal in a documented situation.
The same French example is preserved in both languages.

Types: `bug` (fix), `improvement` (compatible improvement), and `feature` (compatible new feature).
`breaking = true` signals a compatibility break and requires a major version.
The approved SemVer policy is in [versioning.toml](../versioning.toml).
SemVer distinguishes patch, minor, and major versions.

The summary must be one paragraph of at most 500 characters, without personal data or secrets.
The `released_in` field is reserved for the preparation tool.
Do not fill it in to bypass a check.
Processed fragments remain versioned to preserve categories and versions.

An issue reported or closed without a fix does not create a version.
Fragments describe changes actually delivered.
Two features in the same release produce only one minor increment.

See the [versioning guide](../docs/VERSIONNAGE.en.md) for commands.
