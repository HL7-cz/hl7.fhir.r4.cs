Český jazykový balíček pro HL7 FHIR R4 spravuje HL7 Česká republika.
Obsahuje české překlady číselníků a dalších zdrojů FHIR.

Součástí jsou také české názvy jazyků BCP 47 a zemí ISO 3166-1.
Překlady jsou distribuovány jako supplementy původních kódových systémů.

Dostupný obsah najdete v [přehledu překladů](artifacts.html).

### Použití překladů

Globální supplementy se uplatní automaticky, pokud je má terminologický server načtené a podporuje jejich globální použití. Pro české názvy požadujte jazyk `cs` (například parametrem `displayLanguage=cs` při expanzi ValueSetu).

V `Coding.system` i `ValueSet.compose.include.system` se nadále používá identifikátor původního kódového systému, například `urn:ietf:bcp:47` nebo `urn:iso:std:iso:3166`. URL supplementu se na tato místa nedosazuje. Pro běžné použití těchto globálních překladů není nutné přidávat do ValueSetu explicitní odkaz na supplement.
