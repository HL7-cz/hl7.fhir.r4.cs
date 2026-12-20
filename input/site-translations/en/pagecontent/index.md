The Czech language pack for HL7 FHIR R4 is maintained by HL7 Czech Republic.
It contains Czech translations of FHIR code systems and other FHIR resources.

It also includes Czech names for BCP 47 languages and ISO 3166-1 countries.
Translations are distributed as supplements to the original code systems.

Available content is listed in the [translation summary](artifacts.html).

### Using the translations

Global supplements are applied automatically when the terminology server has loaded them and supports their global use. Request the language `cs` for Czech names (for example, with `displayLanguage=cs` when expanding a ValueSet).

Continue to use the original code system identifier in `Coding.system` and `ValueSet.compose.include.system`, for example `urn:ietf:bcp:47` or `urn:iso:std:iso:3166`. Do not substitute the supplement URL in these elements. Ordinary use of these global translations does not require an explicit supplement reference in the ValueSet.
