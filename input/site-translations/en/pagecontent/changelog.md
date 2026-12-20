This page summarizes changes to the Czech FHIR R4 language pack.
Changes in the working version may be revised before publication.

### 0.1.0 – first release in preparation

Updated on 14 December 2026. This version has not yet been officially released.

#### Translations and terminology

- Czech translations of FHIR code systems are provided as supplements to the original code systems. Available content is listed in the [translation summary](artifacts.html).
- Added a [supplement with Czech BCP 47 language names](CodeSystem-bcp47-cs.html). Language names start with lowercase letters in accordance with Czech spelling rules.
- Added a [supplement with Czech ISO 3166-1 country names](CodeSystem-iso3166-1-cs.html) covering 249 countries and territories. It includes alpha-2, alpha-3 and numeric codes (747 entries in total). Country names retain their initial capital letters.
- Language and country names are based on Unicode CLDR 48.
- Updated the terminology dependency to `hl7.terminology.r4#7.5.0`. The package targets FHIR R4 (4.0.1).
- Documented language pack versioning, source version records and use of specific releases in downstream IGs. The AdministrativeGender translation source is explicitly pinned to version `4.0.1`.

- Clarified FHIR core and THO versioning. AdministrativeGender retains the R4 `4.0.1` definition; the R5 variant is not added to this package.

#### Implementation guide website

- Aligned the visual design with other Czech HL7 publications, using the HL7 Czech logo and shared blue colour palette.
- Added Czech and English versions of the home page, navigation and changelog. Czech remains the default language; both website versions describe the same package of Czech translations.
