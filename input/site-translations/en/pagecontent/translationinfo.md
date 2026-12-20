Czech is the default language of this guide. The English pages are translations and describe the same Czech language pack.

Website content and interface translations are maintained separately from the Czech names and definitions supplied in terminology supplements. Selecting the English website does not change the language of the translations provided by the package.

### Package and source code system versions

Each release of `hl7.fhir.r4.cs` provides a particular set of Czech translations
for specified versions of the original code systems. The package version
identifies that complete set. Individual code systems have their own versions,
which need not match one another or the language pack version.

Sources are FHIR R4 core `4.0.1` and HL7 Terminology `7.5.0`; Czech language
and country names come from CLDR 48. Version `0.1.0` is still in preparation
and has not been officially published. Review of all source versions is ongoing.

This package targets FHIR R4. AdministrativeGender uses the `4.0.1`
definition from R4 core; `5.0.0` belongs to R5 core. For THO terminology,
a code system's business version is independent of its distribution's FHIR
format. Support for multiple code system versions is assessed within R4 use.
Translation availability does not change profile or ValueSet constraints.

A published package is never replaced under the same version number.
Translation corrections, additions and changes to the source baseline are
published as new releases. Downstream IGs should use a specific published
version. Migration also checks the code system versions required by their
ValueSets and any explicit references to older supplements. Adding a dependency
or installing the package on a server does not change those references.

Feedback on either language version and proposed corrections can be submitted to the [Czech language pack repository](https://github.com/HL7-cz/hl7.fhir.r4.cs/issues). Include the page, language and proposed correction.
