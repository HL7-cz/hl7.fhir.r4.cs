# Czech Language Pack for FHIR R4

Maintained by HL7 Czech Republic.

Package ID: `hl7.fhir.r4.cs` (FHIR 4.0.1). The language code is `cs`; the jurisdiction code is `CZ`.

The IG configuration is in `input/hl7.fhir.r4.cs.xml`. Czech translations are edited in `translations/cs`. Only files containing Czech translations are copied to `input/translations/cs`, where the Publisher reads them to create language-pack supplements.

The repository is currently named `HL7-cz/hl7.fhir.r4.cz`; its [continuous build](https://build.fhir.org/ig/HL7-cz/hl7.fhir.r4.cz/) is not an official release. If the repository is renamed to `hl7.fhir.r4.cs`, update the CI build registration and this link as well.

## Supplement workgroups

Supplements do not inherit `structuredefinition-wg` from the source CodeSystem. This extension identifies the owner of the supplement itself, which need not be the owner of the original terminology. Any requirement for a workgroup under HL7 publication rules must be resolved for the Czech language pack rather than satisfied by copying source ownership.

The WG column in `translations/sources.csv` describes the source CodeSystem for reference only; multiple source WG codes are separated by `|`.

## Preparing translation sources

Run `python3 script/prepare_translations.py` to populate missing or empty PO files in `translations/cs` from cached `hl7.fhir.r4.core#4.0.1` and `hl7.terminology.r4#7.5.0`. Nonempty PO files are preserved. The script does not write to `input`. The inventory in `translations/sources.csv` records source canonicals, versions, packages, workgroups and entry counts.

Translate files in `translations/cs`, then copy those ready to publish (including partial translations) into `input/translations/cs`, for example:

```sh
cp translations/cs/CodeSystem-event-status.po input/translations/cs/
```

Keep entirely untranslated files out of `input/translations/cs`: the Publisher creates a supplement for every input PO file, even when it has no translations. The `translations/po`, `translations/json` and `translations/xliff` folders are generated build output and may be overwritten; use `translations/cs` for manual work.

The scope includes CodeSystems with HL7 canonical URLs and supplied concepts, excluding supplements and external terminologies. Where resource identifiers or canonical URLs overlap, FHIR R4 takes precedence over THO to keep one translation source per CodeSystem, except for explicit entries in `SOURCE_PACKAGES` in the preparation script. `appointment-cancellation-reason` uses the complete THO 7.5.0 definition (CodeSystem version 2.1.1), rather than the R4 core example. Update the package versions in the script and IG dependency together when changing the translation baseline.

Newly prepared PO files identify their source with an extracted comment:

```po
#. fhir:sourceCanonical: http://terminology.hl7.org/CodeSystem/appointment-cancellation-reason|2.1.1
```

The same optional `fhir:sourceCanonical` annotation is supported in all three
translation input formats by the locally modified Publisher:

- PO: the extracted comment shown above.
- JSON: a top-level `"fhir:sourceCanonical": "canonical-url|version"` property.
- XLIFF: a `fhir:sourceCanonical="canonical-url|version"` attribute on the root
  `xliff` element, with `xmlns:fhir="http://hl7.org/fhir"`. XML namespace matching
  uses the namespace URI, so an equivalent prefix also works.

All three formats use the same exact canonical URL and version resolution and
the same resource type and ID checks. An empty, missing-version, unavailable or
mismatched explicit source fails the build instead of selecting another
dependency. Files without the annotation retain the old lookup by type and ID.
This is a local Publisher enhancement, not a standard FHIR translation format
annotation or a feature of the published 3.0.11 distribution. Translation
converters and producers have not been changed to emit this metadata
automatically; preserve it when preparing or converting a versioned input.
Its source and regression tests are in the fork's
`fix/explicit-translation-source` branch, with a separate local worktree at
`kruzikh/fhir-ig-publisher.worktrees/explicit-translation-source`.
When changing a source, review changed English strings and Czech translations
together before updating the comment in both working and published PO files.

## Validation and source versions

`pin-canonicals=pin-none` deliberately disables automatic version selection.
Testing `pin-all` with Publisher 3.0.11 selected versions different from
`translations/sources.csv` for 30 generated supplements and also pinned the
external BCP 47 system. The supplement generator must preserve the version of
the source it actually translates; generic pinning is not a substitute. Check
the generated supplements against the translation inventory after changing the
generator or dependencies.

`input/ignoreWarnings.txt` currently suppresses no messages. The temporary
rules for `caseSensitive` and missing `experimental` have been removed after
verifying that the custom Publisher fixes these defects in generated content.

The proposed generator fix is maintained in the local checkout of
`kruzikh/fhir-ig-publisher`, on branch `fix/language-supplement-metadata`, in
`PublisherIGLoader.makeSupplement`. It omits `caseSensitive`, takes
`experimental` from the language-pack IG, and retains the actual source version
in `supplements`. This fix is also included in the separate explicit-source
worktree described above. A locally built JAR is installed in
`input-cache/publisher.jar`. Keep automatic Publisher updates from replacing
this custom build until the necessary changes are available upstream. Compare
actual source selection with `translations/sources.csv` after dependency changes.

Missing definitions of `codesystem-supplement-type` and
`codesystem-supplement-global` remain unresolved and are not suppressed. Obtain
the official definitions from their maintainers when available; do not publish
locally invented definitions under HL7 canonical URLs. Workgroup ownership,
OID allocation, and global application of PO-generated supplements also remain
release follow-up items.

## Global BCP 47 language supplement

`input/resources/CodeSystem-bcp47-cs.json` is a manually maintained global
language-pack supplement for `urn:ietf:bcp:47`. It supplies Czech designations
for languages and named variants from Unicode CLDR 48 (`cldr-json` 48.0.0), plus
every code in FHIR R4 Common Languages (4.0.1), without changing the underlying
external code system or the FHIR ValueSets. This is a finite selection from
`http://hl7.org/fhir/ValueSet/all-languages`, which includes arbitrary valid
BCP 47 combinations and cannot be exhaustively enumerated. Add other variants
when required by an IG.

Names come from the CLDR Czech
[languages](https://github.com/unicode-org/cldr-json/blob/48.0.0/cldr-json/cldr-localenames-full/main/cs/languages.json)
and [territories](https://github.com/unicode-org/cldr-json/blob/48.0.0/cldr-json/cldr-localenames-full/main/cs/territories.json)
data. Language names start with a lowercase letter in accordance with Czech
orthography (for example, `čeština`). Where CLDR has no explicit name for a Common Languages regional
variant, its name combines the CLDR language and territory names. CLDR alternate
display and menu keys are excluded because they are not BCP 47 language tags.
The supplement's `copyright` includes the Unicode License V3 notice covering
these names.

The supplement is registered in `input/hl7.fhir.r4.cs.xml` and ships in
`hl7.fhir.r4.cs`. Consumers load it by depending on this language pack. Its
`codesystem-supplement-type` is `lang-pack` and `codesystem-supplement-global` is
`true`, so it is intended to apply without an explicit ValueSet supplement
reference.

The target terminology service is `https://tx.hl7.cz/r4`. Its operator must load
the language pack and verify that the global supplement is applied to its
BCP 47 provider. Check both `CodeSystem/$lookup` and `ValueSet/$expand` with
`displayLanguage=cs`; publishing the package alone does not install it there.

The Publisher's language switcher also needs support for reading these global
supplement designations when generating `languages.json`. Publishers without
that support may still show an English name or no name. Keep the manually
authored supplement in `input/resources`; the translation preparation script
does not generate it from the external BCP 47 registry.
