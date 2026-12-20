# Czech Language Pack for FHIR R4

Maintained by HL7 Czech Republic.

HL7 CZ OID allocation rules are in [docs/OID-POLICY.md](docs/OID-POLICY.md),
with assignments and proposed branches recorded in [oid-registry.json](oid-registry.json).
The root `2.16.840.1.113883.2.40.2.1` is approved for this language pack and
configured as `auto-oid-root`. Keep the Publisher's `input/oids.ini` in Git to
preserve resource OIDs across builds. Other proposed branches remain unapproved.

Package ID: `hl7.fhir.r4.cs` (FHIR 4.0.1). The language code is `cs`; the jurisdiction code is `CZ`.

The IG configuration is in `input/hl7.fhir.r4.cs.xml`. Czech translations are edited in `translations/cs`. Only files containing Czech translations are copied to `input/translations/cs`, where the Publisher reads them to create language-pack supplements.

## Versioning and releases

Each released language pack is an immutable set of reviewed translations over
explicitly selected source versions. Source CodeSystems have their own versions:
AdministrativeGender `4.0.1` and ActCode `11.0.0` can belong to the same language
pack release. The package version identifies the complete translation set.

The current `0.1.0` build is still in preparation. Source packages are R4 core
`4.0.1` and THO `7.5.0`, with CLDR `48.0.0` used for language and country names;
pinning and review of all translations are not complete. Downstream release IGs
must select a specific published language pack version. Published archives are
never replaced under the same package ID and version.

See [the versioning and release policy](docs/LANGUAGE-PACK-VERSIONING.md) for
source provenance, exact source annotations, release numbering, evidence to
retain with each release, and downstream IG/TX migration. AdministrativeGender
is pinned to `http://hl7.org/fhir/administrative-gender|4.0.1` in both PO inputs
and has been verified in the built package.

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

The scope includes CodeSystems with HL7 canonical URLs and supplied concepts, excluding supplements and external terminologies. Where resource identifiers or canonical URLs overlap, FHIR R4 takes precedence over THO for the base PO translation source, except for explicit entries in `SOURCE_PACKAGES` in the preparation script. Additional supported versions are managed explicitly in the pilot manifest described below. `appointment-cancellation-reason` uses the complete THO 7.5.0 definition (CodeSystem version 2.1.1), rather than the R4 core example. Update the package versions in the script and IG dependency together when changing the translation baseline.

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
annotation or a feature of the published 3.0.11 distribution. External
translation converters may not retain this metadata; preserve and verify it
when preparing or converting a versioned input. The local preparation script
emits the annotation for new files but preserves existing nonempty files.
Its source and regression tests are in the fork's
`fix/explicit-translation-source` branch, with a separate local worktree at
`kruzikh/fhir-ig-publisher.worktrees/explicit-translation-source`.
When changing a source, review changed English strings and Czech translations
together before updating the comment in both working and published PO files.

### Checking and pinning existing translations

IPS and DICOM supplements remain outside `hl7.fhir.r4.cs`; this migration keeps
their existing distribution. The pinning command explicitly excludes their systems.

Preview pinning against the reviewed source choices in the version matrix:

```sh
python3 script/prepare_translations.py --pin-existing \
  --source-matrix docs/language-pack-version-matrix.csv \
  --dry-run --report /tmp/czech-source-pinning-preview.json
```

Apply the matching cases and retain a report:

```sh
python3 script/prepare_translations.py --pin-existing \
  --source-matrix docs/language-pack-version-matrix.csv \
  --report docs/source-pinning-report.json
```

This mode checks the specified cached package, source canonical, version and ID,
and compares every active PO source entry with that definition. It accepts a
`msgctxt` or a single unambiguous `#:` reference. It checks both existing copies
before changing either, adds only the source annotation, and preserves translation
text and line endings. It does not generate PO files, publish working translations
or rewrite `translations/sources.csv`. Without `--source-matrix`, pinning uses
the source choices already recorded in `translations/sources.csv`.

Changed source texts, IDs, conflicting annotations, fuzzy translations, ambiguous
references and missing matrix entries are reported for review; the affected pair
is left unchanged. Untranslated files are skipped. Exit status `1` means review
items remain, even if other matching pairs were pinned successfully. A dry run
does not modify PO files; an explicitly requested JSON report is still written.

The first pass pinned 44 pairs; two were already pinned. The subsequent
[review decisions](docs/source-pinning-decisions.json) resolved all 28 cases
by retaining their verified R4 source. There are now 123 pinned working
translations, including 113 publication inputs. Ten working files were
not copied into publication. The [current report](docs/source-pinning-report.json)
is an idempotence check with no remaining review items.

See the [CodeSystem and translation changes](docs/CODESYSTEM-TRANSLATION-CHANGES.md)
for the content-level review. Five missing HL7 supplements were imported verbatim
from `hl7.fhir.cz.tx-terminology#1.0.0`; 44 `o*`, `p*` and `name*` CodeSystems
were translated separately. The subsequent archive contains 115 supplements
(113 PO inputs and two manual supplements). The corrected source manifest retains the
R4 context and adds no R5 core supplement.
See [translation input verification](docs/translation-input-verification.json).
Run regression checks with
`PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s script -p test_prepare_translations.py`.

## Source versions within the FHIR R4 context

[`translation-manifest.json`](translation-manifest.json) explicitly declares
FHIR `4.0.1` and currently retains the existing AdministrativeGender `4.0.1`
PO supplement. AdministrativeGender `5.0.0` belongs to R5 core and has been
removed from the R4 publication inputs. Its earlier request-scoped experiment
is archived under `docs/experiments/administrative-gender-cross-fhir`.

```sh
python3 script/generate_versioned_supplements.py --check
```

The generator supports distinct identities for additional source versions, but
rejects source packages from another FHIR release context. CodeSystem business
versions remain independent: THO ActCode `11.0.0` is available in both the R4
and R5 THO distributions. A multi-version THO pilot must use versions relevant
to the same R4 environment; it has not yet been selected.

[Scope, THO versioning and native endpoint checks](docs/MULTI-VERSION-SUPPLEMENTS.md).
The expected supplement count remains 115. No new IG build or server
installation was performed by this correction.

## Validation and source versions

The proposed R4 terminology baseline and coordinated IG migration are documented
in [docs/CZ-R4-TERMINOLOGY-BASELINE.md](docs/CZ-R4-TERMINOLOGY-BASELINE.md).
The [version matrix](docs/language-pack-version-matrix.csv) compares 83 systems;
its [supporting inventory](docs/cz-ig-terminology-inventory.json) distinguishes
working configurations and generated resources from fixed package snapshots.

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
this custom build until the necessary changes are available upstream. The installed
JAR also contains the [PO escape decoding fix](docs/patches/fhir-core-po-newlines.patch)
from FHIR Core: `PoGetTextProducer` opts into decoding PO escape sequences exactly
once, while existing `POSource` callers retain their original representation.
The patch includes regression tests. `input-cache/publisher-build-info.json`
records its source, SHA-256 and the backup of the preceding JAR. Compare
actual source selection with `translations/sources.csv` after dependency changes.

Missing definitions of `codesystem-supplement-type` and
`codesystem-supplement-global` remain unresolved and are not suppressed. Their
addition is tracked in [FHIR-60132](https://jira.hl7.org/browse/FHIR-60132).
Obtain the official definitions from their maintainers when available; do not publish
locally invented definitions under HL7 canonical URLs. Workgroup ownership
and global application of PO-generated supplements also remain release follow-up
items. OID allocation is enabled under the approved language-pack root; its
registration in the central FHIR IG Registry remains a follow-up item.

The locally modified Publisher supports `lang-pack-global`, but the parameter
is missing from the `ig-parameters` CodeSystem in `hl7.fhir.uv.tools.r4#1.3.1`,
causing two validation errors. The request to define and document it is tracked
in [fhir-tools-ig#20](https://github.com/FHIR/fhir-tools-ig/issues/20).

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

## Global ISO 3166-1 country supplement

`input/resources/CodeSystem-iso3166-1-cs.json` supplies Czech designations for
`urn:iso:std:iso:3166` as a global language-pack supplement. It covers the 249
countries and territories listed in FHIR R4
[ISO 3166-1 alpha-2](https://hl7.org/fhir/R4/valueset-iso3166-1-2.html), with all
three code forms: alpha-2, alpha-3 and numeric (747 concepts). For example,
`CZ`, `CZE` and `203` all have the Czech designation `Česko`. Numeric codes are
strings, preserving leading zeroes such as `004`.

Czech names are the default territory names from Unicode CLDR 48
([territories.json](https://github.com/unicode-org/cldr-json/blob/48.0.0/cldr-json/cldr-localenames-full/main/cs/territories.json));
alpha-3 and numeric mappings come from the same release's
[codeMappings.json](https://github.com/unicode-org/cldr-json/blob/48.0.0/cldr-json/cldr-core/supplemental/codeMappings.json).
Unlike language names, country names retain their initial capital letters.
The resource includes its source attribution and the Unicode License V3 notice.
Macroregions, CLDR alternate-name keys, historical countries and user-assigned
ISO codes are outside this supplement's scope. All three code sets were checked
against expansions of the corresponding FHIR R4 ValueSets on tx.hl7.cz.

The supplement is registered in `input/hl7.fhir.r4.cs.xml` and ships in
`hl7.fhir.r4.cs`. Existing ISO 3166-1 ValueSets use the original system URI; no
replacement ValueSets are introduced. This is a manually maintained external
terminology supplement, like the BCP 47 supplement, and is not generated by
`prepare_translations.py`. To make Czech names available centrally, the
operator of `https://tx.hl7.cz/r4` must load the package and verify supplement
application with `displayLanguage=cs`.

## Publication template

`ig.ini` uses the local child template in `ig-template/`, inheriting
`fhir2.base.template#current`. It shares the HL7 Czech logo and colour palette
with CZ Core and other Czech HL7 publications, while retaining the base
template's multilingual rendering. Edit the child template; the root
`template/` directory is generated by IG Publisher.

For local template testing, `ig.ini` maps `fhir2.base.template` to the local
`ig-template-base2` checkout. The child retains only Czech branding; translations,
HTML table fragments and JavaScript come from that base. This mapping requires
`"allow-template-overrides": true` in `~/.fhir/fhir-settings.json` and is ignored
by CI, which continues to use `fhir2.base.template#current`. Adjust or remove the
absolute local path when using another checkout.


## Canonical URL

The canonical base for this language pack is `https://hl7.cz/fhir/langs/cs`.
The IG and all authored and generated supplements use this namespace.
The package identifier remains `hl7.fhir.r4.cs`.

## Website languages

Czech (`cs`) is the default website language; English (`en`) is enabled with
`i18n-lang`. English page and menu sources live in `input/site-translations/en`,
registered through `translation-sources`. Paths there mirror paths below
`input/`, for example `pagecontent/changelog.md` and `includes/menu.xml`.
Maintain the Czech and English changelogs as Markdown. IG metadata and page
titles carry English FHIR translation extensions in the IG XML.

Publisher generates `cs/` and `en/` website directories and the inherited
language selector. These languages describe a single package of **Czech**
translations: keep website translations separate from the terminology input
in `input/translations/cs`.
