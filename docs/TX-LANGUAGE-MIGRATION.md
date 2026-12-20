# Přesun českých překladů z terminologického balíčku

Kontrola: 2026-12-13. Jde o návrh migrace, nikoli provedené odebrání zdrojů.

## Podklady

- Stávající balíček má v manifestu ID `hl7.fhir.cz.tx-terminology#1.0.0`.
- Porovnán poslední lokální archiv v repozitáři `tx-terminology`:
  `build_package/hl7.fhir.cz.tx-terminology#1.0.0/20261123-171138/hl7.fhir.cz.tx-terminology-1.0.0.tgz`.
  Obsahuje 28 CodeSystem, 68 ValueSet a jeden ImplementationGuide; z CodeSystem je 17 supplementů.
- Na živém `https://tx.hl7.cz/r4` byla potvrzena shoda URL, verzí a `supplements`
  všech těchto 17 supplementů. Příslušnost k balíčku je doložena lokálním
  archivem; samotné vyhledávání na serveru původní balíček nedokládá.
- Server neaplikoval filtr `content=supplement`. Kontrola proto prošla všech
  2080 vrácených CodeSystem ve dvou stránkách a supplementy vybrala lokálně.
- Porovnán aktuální `output/package.tgz`, balíček `hl7.fhir.r4.cs#0.1.0`.
  Jeho SHA-256 a podrobná zjištění jsou v [JSON auditu](tx-language-migration.json).

## Cílové uspořádání

1. `hl7.fhir.r4.cs`: české překlady FHIR R4 core a HL7 Terminology (THO),
   včetně HL7 V2 a V3 číselníků reprezentovaných jako FHIR CodeSystem.
   Stávající BCP 47 a ISO 3166 supplementy také konsolidovat sem.
   V2 a V3 v názvu číselníku nejsou důvodem pro nové balíčky nebo změnu
   FHIR verze serializace.
2. Překlady IPS ponechat samostatně, mimo `hl7.fhir.r4.cs`. Při této migraci
   supplement `absent-unknown-uv-ips-cz` nevyjímat z dosavadní distribuce.
   Případný samostatný balíček a jeho ID jsou oddělené rozhodnutí.
3. Překlady DICOM také ponechat mimo `hl7.fhir.r4.cs`. Supplement `dcm-cz`
   při této migraci nevyjímat z dosavadní distribuce. Zachovat jeho vlastní
   správu, určení zdrojového vydání a překladové i licenční podmínky.
4. R4B/R5 jazykové balíčky zakládat podle potřeby překládat příslušné verze
   FHIR core. Číslo endpointu serveru samo neurčuje verzi doplňovaného číselníku.
5. Národní originální číselníky, české ValueSety a ConceptMap ponechat
   v terminologických produktech. Nedělat z českého originálu překladový supplement.

Jazykový balíček může překládat core, THO i jinou specifikaci; viz
[Language Packs](https://build.fhir.org/ig/FHIR/ig-guidance/branches/languages/lang-pack.html).
Rozdělení podle domény je rozhodnutí o správě a vydávání, nikoli povinnost
vytvářet balíček pro každý číselník.

## Deset překryvů: kandidáti k vyjmutí až po ověření náhrady

Všechny kódy původních deseti supplementů jsou přítomny v odpovídajících
nových supplementech. To však neznamená shodu cílové verze ani překladu.

| Původní ID | Původní `supplements` | Nový `supplements` |
| --- | --- | --- |
| `administrative-gender-cz` | `http://hl7.org/fhir/administrative-gender&#124;4.0.1` | `http://hl7.org/fhir/administrative-gender&#124;5.0.0` |
| `allergy-intolerance-category-cz` | `http://hl7.org/fhir/allergy-intolerance-category` | `http://hl7.org/fhir/allergy-intolerance-category&#124;5.0.0` |
| `allergy-intolerance-clinical-cz` | `http://terminology.hl7.org/CodeSystem/allergyintolerance-clinical&#124;1.0.1` | `http://terminology.hl7.org/CodeSystem/allergyintolerance-clinical&#124;0.5.0` |
| `allergy-intolerance-criticality-cz` | `http://hl7.org/fhir/allergy-intolerance-criticality&#124;4.0.1` | `http://hl7.org/fhir/allergy-intolerance-criticality&#124;5.0.0` |
| `allergy-intolerance-type-cz` | `http://hl7.org/fhir/allergy-intolerance-type&#124;4.0.1` | `http://hl7.org/fhir/allergy-intolerance-type&#124;5.0.0` |
| `allergy-intolerance-verification-cz` | `http://terminology.hl7.org/CodeSystem/allergyintolerance-verification&#124;1.0.1` | `http://terminology.hl7.org/CodeSystem/allergyintolerance-verification&#124;0.5.0` |
| `bcp47-cs-supplement` | `urn:ietf:bcp:47` | `urn:ietf:bcp:47` |
| `coverage-selfpay-cz` | `http://terminology.hl7.org/CodeSystem/coverage-selfpay&#124;1.0.1` | `http://terminology.hl7.org/CodeSystem/coverage-selfpay&#124;0.1.0` |
| `iso-3166-cs-supplement` | `urn:iso:std:iso:3166` | `urn:iso:std:iso:3166` |
| `request-priority-cz` | `http://hl7.org/fhir/request-priority&#124;4.0.1` | `http://hl7.org/fhir/request-priority&#124;5.0.0` |

**Aktuální balíček ještě není bezpečná náhrada.** Například původní
`administrative-gender-cz` doplňuje verzi `4.0.1`, ale nový supplement
v aktuálním výstupu deklaruje `5.0.0`. U THO se liší například
`coverage-selfpay` (`1.0.1` oproti `0.1.0`). Je potřeba určit podporované
verze podle skutečně používaných terminologií na serveru a přidat či opravit
versionované supplementy. Verzi nelze odvodit jen z názvu balíčku nebo shody kódů.

U deseti překryvů se také liší 62 českých názvů. Některé změny mohou být
opravou, například CLDR názvy; nejde o seznam chyb. Příklady:

- `coverage-selfpay#pay`: „úhrada“ → „samoplátce“.
- `request-priority#routine`: „rutinně“ → „běžná“.
- `allergyintolerance-clinical#resolved`: „vyřešeno“ → „již nepřítomná“.

Rozhodnutí o preferovaném názvu a případných synonymních designations musí
být vědomé. Přenést a zkontrolovat je potřeba také české definice, nejen názvy.
Podrobný audit rozdílů níže eviduje názvy, nikoli úplnou ekvivalenci definic.

## Sedm supplementů bez náhrady v aktuálním balíčku

| Původní ID | Rozsah a cílové umístění |
| --- | --- |
| `absent-unknown-uv-ips-cz` | Ponechat samostatně mimo `hl7.fhir.r4.cs`; při této migraci nevyjímat |
| `dcm-cz` | Ponechat samostatně mimo `hl7.fhir.r4.cs`; při této migraci nevyjímat |
| `reaction-event-severity-cz` | Doplnit překlady do `hl7.fhir.r4.cs` |
| `v2-0131-cz` | Doplnit překlady do `hl7.fhir.r4.cs` |
| `v3-ActCode-cz` | Doplnit překlady do `hl7.fhir.r4.cs` |
| `v3-NullFlavor-cz` | Doplnit překlady do `hl7.fhir.r4.cs` |
| `v3-RoleCode-cz` | Doplnit překlady do `hl7.fhir.r4.cs` |

Těchto sedm supplementů se nyní nesmí vyjmout bez převodu překladů. Samotná
existence prázdného PO souboru v překladovém inventáři není náhradou.

## Zachovat terminologický obsah a opravit odkazy

V aktuálním archivu ponechat 11 původních českých CodeSystem a 68 ValueSetů.
Obsahují například terminologie ÚZIS, NCEZ, VZP a SÚKL; nejsou duplicitními
překlady číselníků HL7. ConceptMap se zachovávají také, pokud jsou v dalších
verzích či zdrojích; porovnávaný archiv žádnou neobsahuje.

Celkem 15 ValueSetů má 16 explicitních odkazů na URL původních supplementů,
zejména přes rozšíření `valueset-supplement`. Při migraci opravit tyto odkazy
na skutečnou náhradu; globální příznak sám explicitní závislost neopraví:

- `absent-unknown-uv-ips-cz`: `eHDSIAbsentOrUnknownAllergy`, `eHDSIAbsentOrUnknownDevice`.
- `administrative-gender-cz`: `administrative-gender-cz`.
- `allergy-intolerance-category-cz`: `allergy-intolerance-category-cz`.
- `allergy-intolerance-clinical-cz`: `allergy-intolerance-clinical-cz`.
- `allergy-intolerance-criticality-cz`: `allergy-intolerance-criticality-cz`.
- `allergy-intolerance-type-cz`: `allergy-intolerance-type-cz`.
- `allergy-intolerance-verification-cz`: `allergy-intolerance-verification-cz`.
- `coverage-selfpay-cz`: `cz-coverage-type`.
- `dcm-cz`: `cz-modality`.
- `reaction-event-severity-cz`: `allergy-intolerance-severity-cz`.
- `request-priority-cz`: `request-priority-cz`.
- `v2-0131-cz`: `contactrole-cz`.
- `v3-ActCode-cz`: `cz-coverage-type`.
- `v3-RoleCode-cz`: `personal-relationship-cz`, `v3-ServiceDeliveryLocationRoleType-cz`.

## Pořadí migrace

1. Ve vstupech dokončeno: pět chybějících HL7 překladů bylo převzato beze změny
   z archivovaného balíčku; viz [záznam importu](tx-translation-import.json).
   Nový build a jeho ověření čekají na uživatele. IPS a DICOM z přesunu vyloučeny.
2. Sjednotit cílové canonical URL a verze s terminologiemi skutečně načtenými
   na serveru. Zkontrolovat všechny české názvy a definice.
3. Vydat neměnnou verzi náhradních balíčků, prověřit licenční podmínky a
   otestovat jejich společné načtení se zdrojovými terminologiemi.
4. Připravit novou verzi terminologického balíčku: upravit přímé odkazy
   ValueSetů a závislosti a teprve poté vyřadit nahrazené supplementy.
   Odstranit je ze vstupů i z výstupů, které `build_npm.sh` znovu balí.
5. Ověřit `$lookup`, `$expand` a `$validate-code` v češtině pro původní
   systémy a jejich podporované verze. Kde se supplement použije, zkontrolovat
   také `used-supplement`. Vyzkoušet české národní ValueSety s přímými odkazy.
6. Na serveru odstranit staré aktivní načtení supplementů až po funkčním
   ověření náhrady. Samotné odebrání JSON z nového archivu nezaručuje odstranění
   dříve načtené verze z knihovny či cache serveru.
7. Publikované staré balíčky a canonical URL archivovat. Neměnit historický
   obsah vydané verze `1.0.0`; přesun vydat jako novou verzi a zdokumentovat
   nástupnické URL. Před vyřazením starých URL prověřit také další konzumenty.

Cílový stav tohoto přesunu: 15 HL7 a obecných jazykových supplementů má vlastníka
v `hl7.fhir.r4.cs` a terminologický balíček je už neduplikuje. IPS a DICOM
zůstávají spravovány samostatně a při tomto přesunu se nevyjímají.
V této kontrole nebyly měněny zdroje terminologického balíčku ani živý server.
