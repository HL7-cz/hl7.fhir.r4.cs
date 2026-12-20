# Přehled provedených změn připínání zdrojů

Datum: 2026-12-13.

## Co se změnilo

- Přípravný skript má nový kontrolní režim `--pin-existing`, volbu přezkoumané
  matice `--source-matrix`, náhled `--dry-run` a JSON zprávu `--report`.
- Před přidáním anotace ověřuje konkrétní cached balíček, canonical URL,
  verzi a ID zdroje a všechny aktivní anglické texty PO. Kontroluje obě
  existující kopie před úpravou kterékoli z nich.
- První běh doplnil anotace do 44 dvojic; dvě již byly připnuté. Následná
  revize dořešila 28 případů volbou přesného původního zdroje R4 core.
- Celkem je připnuto 74 pracovních překladů, z toho 64 má také kopii v
  `input/translations/cs`. Deset pracovních překladů nebylo automaticky publikováno.
- Během hromadného připínání přibylo 134 anotací: 62 dvojic a deset pracovních
  souborů. Původní bytes za přidaným prvním řádkem zůstaly zachované; anglické
  ani české texty a konce řádků se neměnily. Dříve připnuté AdministrativeGender
  a appointment-cancellation-reason se znovu neupravovaly.
- Matice byla rozšířena ze 73 na 83 systémů o deset přeložených pracovních souborů.
- IPS a DICOM zůstávají mimo tento balíček. Dosavadní terminologický balíček
  ani živý TX server nebyly touto změnou upraveny.

## Ukázka změny PO

Před změnou začínal soubor hlavičkou:

```po
msgid ""
msgstr ""
```

Po připnutí má navíc první řádek, například pro account-status:

```po
#. fhir:sourceCanonical: http://hl7.org/fhir/account-status|4.0.1
msgid ""
msgstr ""
```

## Soubory k revizi

- [Skript](../script/prepare_translations.py).
- [Regresní testy](../script/test_prepare_translations.py): 14 kontrolních scénářů.
- [Diff skriptu, testů a PO proti Git HEAD](source-pinning.patch).
- [Rozhodnutí pro 28 původně sporných případů](source-pinning-decisions.json).
- [Zpráva kontrolovaného připínání](source-pinning-report.json).
- [Matice zdrojů](language-pack-version-matrix.csv).
- [Pravidla verzování](LANGUAGE-PACK-VERSIONING.md).

Diff je proti Git HEAD, takže zahrnuje i dřívější připnutí AdministrativeGender.

## Zdroje všech připnutých překladů

Ve sloupci „Publikovaný vstup“ je existence souboru v `input/translations/cs`;
nejde o potvrzení oficiálního vydání. Číslo v posledním sloupci je verze
původního CodeSystem, nikoli verze language packu.

| Pracovní PO soubor | Publikovaný vstup | Změna při hromadném připínání | Zdrojový balíček | Cílová verze číselníku |
| --- | --- | --- | --- | --- |
| [CodeSystem-abstract-types.po](../translations/cs/CodeSystem-abstract-types.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-accepting-patients.po](../translations/cs/CodeSystem-accepting-patients.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `1.0.0` |
| [CodeSystem-account-status.po](../translations/cs/CodeSystem-account-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-cardinality-behavior.po](../translations/cs/CodeSystem-action-cardinality-behavior.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-condition-kind.po](../translations/cs/CodeSystem-action-condition-kind.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-grouping-behavior.po](../translations/cs/CodeSystem-action-grouping-behavior.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-participant-type.po](../translations/cs/CodeSystem-action-participant-type.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-precheck-behavior.po](../translations/cs/CodeSystem-action-precheck-behavior.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-relationship-type.po](../translations/cs/CodeSystem-action-relationship-type.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-required-behavior.po](../translations/cs/CodeSystem-action-required-behavior.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-selection-behavior.po](../translations/cs/CodeSystem-action-selection-behavior.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-action-type.po](../translations/cs/CodeSystem-action-type.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-activity-definition-category.po](../translations/cs/CodeSystem-activity-definition-category.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.0` |
| [CodeSystem-address-type.po](../translations/cs/CodeSystem-address-type.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-address-use.po](../translations/cs/CodeSystem-address-use.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-administrative-gender.po](../translations/cs/CodeSystem-administrative-gender.po) | ano | připnuto dříve | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-adverse-event-actuality.po](../translations/cs/CodeSystem-adverse-event-actuality.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-adverse-event-category.po](../translations/cs/CodeSystem-adverse-event-category.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-adverse-event-causality-assess.po](../translations/cs/CodeSystem-adverse-event-causality-assess.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-adverse-event-causality-method.po](../translations/cs/CodeSystem-adverse-event-causality-method.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-adverse-event-outcome.po](../translations/cs/CodeSystem-adverse-event-outcome.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-adverse-event-seriousness.po](../translations/cs/CodeSystem-adverse-event-seriousness.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-adverse-event-severity.po](../translations/cs/CodeSystem-adverse-event-severity.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.0` |
| [CodeSystem-allerg-intol-substance-exp-risk.po](../translations/cs/CodeSystem-allerg-intol-substance-exp-risk.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.0` |
| [CodeSystem-allergy-intolerance-category.po](../translations/cs/CodeSystem-allergy-intolerance-category.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-allergy-intolerance-criticality.po](../translations/cs/CodeSystem-allergy-intolerance-criticality.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-allergy-intolerance-type.po](../translations/cs/CodeSystem-allergy-intolerance-type.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-allergyintolerance-clinical.po](../translations/cs/CodeSystem-allergyintolerance-clinical.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `1.0.1` |
| [CodeSystem-allergyintolerance-verification.po](../translations/cs/CodeSystem-allergyintolerance-verification.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-appointment-cancellation-reason.po](../translations/cs/CodeSystem-appointment-cancellation-reason.po) | ano | připnuto dříve | `hl7.terminology.r4#7.5.0` | `2.1.1` |
| [CodeSystem-appointmentstatus.po](../translations/cs/CodeSystem-appointmentstatus.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-care-plan-activity-status.po](../translations/cs/CodeSystem-care-plan-activity-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-care-team-status.po](../translations/cs/CodeSystem-care-team-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-composition-altcode-kind.po](../translations/cs/CodeSystem-composition-altcode-kind.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.0` |
| [CodeSystem-composition-attestation-mode.po](../translations/cs/CodeSystem-composition-attestation-mode.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-composition-status.po](../translations/cs/CodeSystem-composition-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-condition-category.po](../translations/cs/CodeSystem-condition-category.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.0` |
| [CodeSystem-condition-clinical.po](../translations/cs/CodeSystem-condition-clinical.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-condition-state.po](../translations/cs/CodeSystem-condition-state.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.0` |
| [CodeSystem-condition-ver-status.po](../translations/cs/CodeSystem-condition-ver-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-action.po](../translations/cs/CodeSystem-consent-action.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-category.po](../translations/cs/CodeSystem-consent-category.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-data-meaning.po](../translations/cs/CodeSystem-consent-data-meaning.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-performer.po](../translations/cs/CodeSystem-consent-performer.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-policy.po](../translations/cs/CodeSystem-consent-policy.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-provision-type.po](../translations/cs/CodeSystem-consent-provision-type.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-scope.po](../translations/cs/CodeSystem-consent-scope.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consent-state-codes.po](../translations/cs/CodeSystem-consent-state-codes.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-consentverification.po](../translations/cs/CodeSystem-consentverification.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `1.0.1` |
| [CodeSystem-contact-point-system.po](../translations/cs/CodeSystem-contact-point-system.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-contact-point-use.po](../translations/cs/CodeSystem-contact-point-use.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-contactentity-type.po](../translations/cs/CodeSystem-contactentity-type.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.0` |
| [CodeSystem-coverage-selfpay.po](../translations/cs/CodeSystem-coverage-selfpay.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `1.0.1` |
| [CodeSystem-data-absent-reason.po](../translations/cs/CodeSystem-data-absent-reason.po) | ne; pouze pracovní | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-diagnostic-report-status.po](../translations/cs/CodeSystem-diagnostic-report-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-encounter-admit-source.po](../translations/cs/CodeSystem-encounter-admit-source.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-encounter-diet.po](../translations/cs/CodeSystem-encounter-diet.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-encounter-discharge-disposition.po](../translations/cs/CodeSystem-encounter-discharge-disposition.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-encounter-location-status.po](../translations/cs/CodeSystem-encounter-location-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-encounter-participant-type.po](../translations/cs/CodeSystem-encounter-participant-type.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-encounter-special-arrangements.po](../translations/cs/CodeSystem-encounter-special-arrangements.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `1.0.1` |
| [CodeSystem-encounter-status.po](../translations/cs/CodeSystem-encounter-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-encounter-subject-status.po](../translations/cs/CodeSystem-encounter-subject-status.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.1` |
| [CodeSystem-encounter-type.po](../translations/cs/CodeSystem-encounter-type.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `1.0.1` |
| [CodeSystem-event-status.po](../translations/cs/CodeSystem-event-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-link-type.po](../translations/cs/CodeSystem-link-type.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-message-reason-encounter.po](../translations/cs/CodeSystem-message-reason-encounter.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-request-intent.po](../translations/cs/CodeSystem-request-intent.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-request-priority.po](../translations/cs/CodeSystem-request-priority.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-request-resource-types.po](../translations/cs/CodeSystem-request-resource-types.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-request-status.po](../translations/cs/CodeSystem-request-status.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `4.0.1` |
| [CodeSystem-v3-EncounterAdmissionSource.po](../translations/cs/CodeSystem-v3-EncounterAdmissionSource.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `2018-08-12` |
| [CodeSystem-v3-EncounterReferralSource.po](../translations/cs/CodeSystem-v3-EncounterReferralSource.po) | ano | doplněna anotace | `hl7.terminology.r4#7.5.0` | `2.0.1` |
| [CodeSystem-v3-EncounterSpecialCourtesy.po](../translations/cs/CodeSystem-v3-EncounterSpecialCourtesy.po) | ano | doplněna anotace | `hl7.fhir.r4.core#4.0.1` | `2018-08-12` |

## Ověření

- Regresní testy skriptu prošly (14 scénářů).
- Opakovaný kontrolní běh nad výslednou maticí potvrdil 74 připnutých souborů,
  nulu dalších změn a nulu případů k dořešení.
- První integrační build po 44 dvojicích potvrdil všech 46 tehdy připnutých
  publikovaných zdrojů, stabilní OID a vyloučení IPS/DICOM.
- Závěrečný build proti `tx.fhir.org/r4` dokončen: 66 supplementů, všechny
  publikované PO vstupy mají přesný cíl a původní OID. QA: 266 chyb,
  151 varování, 1418 informací a žádné rozbité odkazy. Dřívější chyby definic
  rozšíření a parametru zůstávají samostatným úkolem.

## Následné doplnění vstupů

Výše uvedené počty 74/64 a build s 66 supplementy popisují původní hromadné
připnutí. Následně bylo převzato pět chybějících překladů z tx-terminology
a doplněno 44 číselníků `o*`, `p*`, `name*`. Aktuální kontrola zdrojů potvrzuje
123 pracovních a 113 publikačních PO vstupů. Nové sestavení provede uživatel.
Viz [obsahový přehled](CODESYSTEM-TRANSLATION-CHANGES.md).
