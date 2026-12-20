# Změny v číselnících a českých překladech

Tento přehled popisuje změnu výsledného obsahu po hromadném připnutí zdrojů.
Nezahrnuje změny pomocných skriptů ani testů.

## Souhrn

- Aktuální archiv po doplnění překladů obsahuje **115 supplementů**.
  Po opravě FHIR kontextu se další R5 supplement nepřidává; očekávaný počet
  zůstává **115**. Nový build v tomto kroku nebyl proveden.
- U **41 supplementů** se změnila cílová verze původního číselníku v
  `supplements`. Výběr nyní odpovídá ověřenému zdroji překladu.
- **Při původním připínání zůstaly české názvy a definice beze změny.** Při připínání
  se přidala jen anotace zdroje, nikoli nová formulace překladu.
- ID, canonical URL a OID existujících supplementů zůstaly zachované.
- Deset dalších překladů bylo připnuto pouze v pracovní složce. Do výsledného
  balíčku nebyly přidány; jejich zveřejnění je samostatný krok.
- IPS a DICOM zůstávají mimo tento balíček.

Srovnávaný základ je sestavení zaznamenané v podpůrném inventáři před
hromadným připnutím. AdministrativeGender byl opraven už před tímto základem:
jeho dřívější změna `5.0.0` → `4.0.1` proto není součástí níže uvedených 41 změn.
Původní verze v tabulce pocházejí z tehdejší matice; nejsou verzemi starého
balíčku `hl7.fhir.cz.tx-terminology`.

## Změněné cílové verze

Počet položek uvádí koncepty ve výsledném supplementu, nikoli počet všech
konceptů zdrojové terminologie. Odkaz vede na výslednou českou stránku.

| Supplement | Původní cílová verze | Nová cílová verze | Přeložených konceptů ve výstupu |
| --- | --- | --- | ---: |
| [cs-cs-account-status](../output/cs/CodeSystem-cs-cs-account-status.html) | `5.0.0` | `4.0.1` | 5 |
| [cs-cs-address-type](../output/cs/CodeSystem-cs-cs-address-type.html) | `5.0.0` | `4.0.1` | 3 |
| [cs-cs-address-use](../output/cs/CodeSystem-cs-cs-address-use.html) | `5.0.0` | `4.0.1` | 5 |
| [cs-cs-adverse-event-actuality](../output/cs/CodeSystem-cs-cs-adverse-event-actuality.html) | `5.0.0` | `4.0.1` | 2 |
| [cs-cs-adverse-event-category](../output/cs/CodeSystem-cs-cs-adverse-event-category.html) | `0.1.0` | `4.0.1` | 14 |
| [cs-cs-adverse-event-causality-assess](../output/cs/CodeSystem-cs-cs-adverse-event-causality-assess.html) | `0.1.0` | `4.0.1` | 6 |
| [cs-cs-adverse-event-causality-method](../output/cs/CodeSystem-cs-cs-adverse-event-causality-method.html) | `0.1.0` | `4.0.1` | 3 |
| [cs-cs-adverse-event-seriousness](../output/cs/CodeSystem-cs-cs-adverse-event-seriousness.html) | `0.1.0` | `4.0.1` | 8 |
| [cs-cs-allergy-intolerance-category](../output/cs/CodeSystem-cs-cs-allergy-intolerance-category.html) | `5.0.0` | `4.0.1` | 4 |
| [cs-cs-allergy-intolerance-criticality](../output/cs/CodeSystem-cs-cs-allergy-intolerance-criticality.html) | `5.0.0` | `4.0.1` | 3 |
| [cs-cs-allergy-intolerance-type](../output/cs/CodeSystem-cs-cs-allergy-intolerance-type.html) | `5.0.0` | `4.0.1` | 2 |
| [cs-cs-allergyintolerance-clinical](../output/cs/CodeSystem-cs-cs-allergyintolerance-clinical.html) | `0.5.0` | `1.0.1` | 3 |
| [cs-cs-allergyintolerance-verification](../output/cs/CodeSystem-cs-cs-allergyintolerance-verification.html) | `0.5.0` | `4.0.1` | 4 |
| [cs-cs-appointmentstatus](../output/cs/CodeSystem-cs-cs-appointmentstatus.html) | `5.0.0` | `4.0.1` | 10 |
| [cs-cs-care-team-status](../output/cs/CodeSystem-cs-cs-care-team-status.html) | `5.0.0` | `4.0.1` | 5 |
| [cs-cs-composition-attestation-mode](../output/cs/CodeSystem-cs-cs-composition-attestation-mode.html) | `5.0.0` | `4.0.1` | 4 |
| [cs-cs-composition-status](../output/cs/CodeSystem-cs-cs-composition-status.html) | `5.0.0` | `4.0.1` | 4 |
| [cs-cs-condition-category](../output/cs/CodeSystem-cs-cs-condition-category.html) | `0.5.0` | `2.0.0` | 2 |
| [cs-cs-condition-clinical](../output/cs/CodeSystem-cs-cs-condition-clinical.html) | `2.0.0` | `4.0.1` | 6 |
| [cs-cs-condition-ver-status](../output/cs/CodeSystem-cs-cs-condition-ver-status.html) | `0.5.0` | `4.0.1` | 6 |
| [cs-cs-consent-data-meaning](../output/cs/CodeSystem-cs-cs-consent-data-meaning.html) | `5.0.0` | `4.0.1` | 4 |
| [cs-cs-consent-provision-type](../output/cs/CodeSystem-cs-cs-consent-provision-type.html) | `5.0.0` | `4.0.1` | 2 |
| [cs-cs-consent-state-codes](../output/cs/CodeSystem-cs-cs-consent-state-codes.html) | `5.0.0` | `4.0.1` | 6 |
| [cs-cs-consentverification](../output/cs/CodeSystem-cs-cs-consentverification.html) | `0.1.0` | `1.0.1` | 2 |
| [cs-cs-contact-point-system](../output/cs/CodeSystem-cs-cs-contact-point-system.html) | `5.0.0` | `4.0.1` | 7 |
| [cs-cs-contact-point-use](../output/cs/CodeSystem-cs-cs-contact-point-use.html) | `5.0.0` | `4.0.1` | 5 |
| [cs-cs-contactentity-type](../output/cs/CodeSystem-cs-cs-contactentity-type.html) | `0.5.0` | `2.0.0` | 6 |
| [cs-cs-coverage-selfpay](../output/cs/CodeSystem-cs-cs-coverage-selfpay.html) | `0.1.0` | `1.0.1` | 1 |
| [cs-cs-diagnostic-report-status](../output/cs/CodeSystem-cs-cs-diagnostic-report-status.html) | `5.0.0` | `4.0.1` | 10 |
| [cs-cs-encounter-location-status](../output/cs/CodeSystem-cs-cs-encounter-location-status.html) | `5.0.0` | `4.0.1` | 4 |
| [cs-cs-encounter-special-arrangements](../output/cs/CodeSystem-cs-cs-encounter-special-arrangements.html) | `0.1.0` | `1.0.1` | 5 |
| [cs-cs-encounter-status](../output/cs/CodeSystem-cs-cs-encounter-status.html) | `5.0.0` | `4.0.1` | 9 |
| [cs-cs-encounter-subject-status](../output/cs/CodeSystem-cs-cs-encounter-subject-status.html) | `1.0.0` | `2.0.1` | 5 |
| [cs-cs-encounter-type](../output/cs/CodeSystem-cs-cs-encounter-type.html) | `0.1.0` | `1.0.1` | 4 |
| [cs-cs-event-status](../output/cs/CodeSystem-cs-cs-event-status.html) | `5.0.0` | `4.0.1` | 8 |
| [cs-cs-link-type](../output/cs/CodeSystem-cs-cs-link-type.html) | `5.0.0` | `4.0.1` | 4 |
| [cs-cs-request-intent](../output/cs/CodeSystem-cs-cs-request-intent.html) | `5.0.0` | `4.0.1` | 9 |
| [cs-cs-request-priority](../output/cs/CodeSystem-cs-cs-request-priority.html) | `5.0.0` | `4.0.1` | 4 |
| [cs-cs-request-status](../output/cs/CodeSystem-cs-cs-request-status.html) | `5.0.0` | `4.0.1` | 7 |
| [cs-cs-v3-EncounterAdmissionSource](../output/cs/CodeSystem-cs-cs-v3-EncounterAdmissionSource.html) | `4.0.0` | `2018-08-12` | 3 |
| [cs-cs-v3-EncounterSpecialCourtesy](../output/cs/CodeSystem-cs-cs-v3-EncounterSpecialCourtesy.html) | `2.1.0` | `2018-08-12` | 5 |

## Dříve prázdné supplementy

V předchozím inventarizačním výpisu měly následující tři supplementy nulový
počet konceptů. Po připnutí správné R4 definice obsahují existující překlady:

| Supplement | Předchozí počet konceptů | Současný počet |
| --- | ---: | ---: |
| AdverseEventCausalityAssess | 0 | 6 |
| AdverseEventCausalityMethod | 0 | 3 |
| AdverseEventSeriousness | 0 | 8 |

Příčinou byl nesoulad zdrojových kódů a překladových vstupů při výběru jiné
verze. Kódy se nepřejmenovávaly ani nepřeváděly na novější terminologii.
Výsledný balíček nyní neobsahuje žádný prázdný supplement.

## Co je ještě potřeba

Změna zdrojové verze není automatickou úpravou ValueSetů v ostatních IG.
Jejich explicitní verze a odkazy na staré supplementy se musí projít při
koordinované migraci. Pět chybějících HL7 překladů již bylo převzato do vstupů, jak popisuje tabulka
níže. Toto není prohlášení o připravenosti k vydání.

## Oprava konců řádků

Ve čtečce PO v lokálním Publisheru bylo opraveno dekódování `\n` a `\r`.
Kontrola načtených textů potvrdila skutečné konce řádků u definic
EncounterLocationStatus `active` a `completed`, komentáře AdministrativeGender
`unknown` a definice AppointmentStatus `waitlist`. Znění PO překladů se
kvůli této opravě neměnilo. Nový výstup po sestavení ještě nebyl ověřen.

## Převzaté překlady z tx-terminology

Převzato beze změny z archivovaného `hl7.fhir.cz.tx-terminology#1.0.0`:

| Číselník | Verze zdroje | Konceptů | Názvů a definic |
| --- | --- | ---: | ---: |
| reaction-event-severity | 4.0.1 | 3 | 6 |
| v2-0131 | 3.0.0 | 8 | 16 |
| v3-ActCode | 11.0.0 | 11 | 20 |
| v3-NullFlavor | 4.0.0 | 17 | 34 |
| v3-RoleCode | 4.0.0 | 411 | 731 |
| **Celkem** | | **450** | **807** |

České designation s `use.code = definition` byly převedeny do definic konceptů.
Alternativní anglická synonyma se nepovažují za změnu hlavního názvu zdroje.
Původní formulace `CARD` „kardiologická ambulance“ byla zachována;
její vztah k hlavnímu názvu zdroje zasluhuje jazykovou revizi.
[Doklad původu a shody](tx-translation-import.json) obsahuje hash archivu
a každého převzatého zdroje. Původní tx-terminology nebylo upraveno.

## Nové překlady o*, p* a name*

Připraveno **44 číselníků**, **352 konceptů** a **599 názvů a definic**.
Z toho je 592 nových textů a sedm zachovaných názvů v `name-use`.
Pracovní i publikační kopie jsou shodné, připnuté na přesnou verzi zdroje.
Názvy technických datových typů FHIR, vlastní názvy zahraničních programů
a zkratky jsou zachovány. U `payeetype.other` je ve zdroji název `Provider`,
ale definice popisuje třetí stranu; překlad tento rozpor zdroje neopravuje.

| Číselník | Verze zdroje | Konceptů | Názvů a definic |
| --- | --- | ---: | ---: |
| object-role | 4.0.1 | 24 | 48 |
| observation-category | 4.0.1 | 9 | 18 |
| observation-range-category | 4.0.1 | 3 | 6 |
| observation-referencerange-normalvalue | 1.0.0 | 2 | 4 |
| observation-statistics | 4.0.1 | 21 | 42 |
| observation-status | 4.0.1 | 8 | 16 |
| operation-kind | 4.0.1 | 2 | 4 |
| operation-outcome | 4.0.1 | 50 | 50 |
| operation-parameter-use | 4.0.1 | 2 | 4 |
| oral-prosthodontic-material | 4.0.1 | 4 | 8 |
| organization-affiliation-role-for-hie | 2.0.0 | 5 | 10 |
| organization-affiliation-role | 1.0.0 | 16 | 32 |
| organization-alias-type | 3.0.0 | 6 | 12 |
| organization-role | 4.0.1 | 8 | 15 |
| organization-type | 4.0.1 | 12 | 24 |
| orientation-type | 4.0.1 | 2 | 4 |
| parameter-group | 4.0.1 | 9 | 18 |
| participantrequired | 4.0.1 | 3 | 6 |
| participationstatus | 4.0.1 | 4 | 8 |
| payeetype | 4.0.1 | 3 | 6 |
| payment-adjustment-reason | 4.0.1 | 2 | 4 |
| payment-status | 4.0.1 | 2 | 4 |
| payment-type | 4.0.1 | 3 | 6 |
| permitted-data-type | 4.0.1 | 11 | 22 |
| plan-definition-type | 4.0.1 | 4 | 8 |
| practitioner-role | 4.0.1 | 6 | 12 |
| practitioner-specialty | 4.0.1 | 5 | 5 |
| precision-estimate-type | 4.0.1 | 4 | 8 |
| procedure-progress-status-codes | 4.0.1 | 6 | 12 |
| procedure-type | 1.0.0 | 2 | 4 |
| process-priority | 4.0.1 | 3 | 6 |
| product-category | 4.0.1 | 5 | 10 |
| product-status | 4.0.1 | 2 | 4 |
| product-storage-scale | 4.0.1 | 3 | 6 |
| professional-credential-status | 2.0.0 | 8 | 16 |
| program | 4.0.1 | 45 | 45 |
| property-representation | 4.0.1 | 5 | 10 |
| provenance-agent-role | 4.0.1 | 10 | 20 |
| provenance-agent-type | 4.0.1 | 10 | 20 |
| provenance-entity-role | 4.0.1 | 5 | 10 |
| provider-qualification | 4.0.1 | 3 | 6 |
| publication-status | 4.0.1 | 4 | 8 |
| name-assembly-order | 4.0.1 | 4 | 4 |
| name-use | 4.0.1 | 7 | 14 |

[Podrobný soupis](op-name-translation-report.json) a
[kontrola vstupů](translation-input-verification.json). Nový build není součástí
této kontroly. Nové OID přidělí Publisher podle schváleného kořene při sestavení;
stávající příděly nebyly změněny. IPS a DICOM zůstávají mimo balíček.

## Oprava FHIR kontextu pilotu (2026-12-14)

AdministrativeGender `4.0.1` patří do R4 core a zachovává dosavadní identitu,
OID i všech 12 českých textů. Varianta `5.0.0` patří do R5 core; její
experimentální supplement byl odstraněn z publikačních vstupů a archivován.
Test předáním R5 definice do R4 endpointu neodůvodňuje její distribuci v R4.

Generátor nyní kontroluje FHIR kontext zdrojového balíčku. THO číselníky
mají vlastní verze nezávislé na reprezentaci R4/R5; například ActCode
`11.0.0` vracejí oba živé endpointy. Podpora více verzí se bude odvozovat
od skutečného použití v R4. [Podrobnosti a ověření](MULTI-VERSION-SUPPLEMENTS.md).
