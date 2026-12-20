# Verze supplementů v kontextu FHIR R4 a THO

Aktualizováno 2026-12-14 po opravě rozsahu pilotu.

## Opravený rozsah

AdministrativeGender `4.0.1` je součástí FHIR R4 core, zatímco `5.0.0`
pochází z FHIR R5 core. V `hl7.fhir.r4.cs` proto ponecháváme pouze první
z těchto definic. Samostatný supplement `cs-cs-administrative-gender-v5-0-0`
byl odstraněn z publikačních vstupů i z definice IG. Původní PO, canonical URL,
české texty a OID `2.16.840.1.113883.2.40.2.1.16.22` zůstaly zachované.

Původní test s předáním R5 číselníku do R4 endpointu přes `tx-resource`
prokázal technické párování supplementů podle verze, ale neprokázal potřebu
R5 core supplementu v R4 balíčku. Výsledky i experimentální JSON jsou uchovány
v [archivu experimentu](experiments/administrative-gender-cross-fhir/README.md).
Nejde o obsah určený k instalaci nebo publikaci.

[Manifest](../translation-manifest.json) nyní výslovně určuje FHIR `4.0.1`
a obsahuje jen stávající R4 AdministrativeGender. Generátor kontroluje, zda
FHIR verze deklarovaná zdrojovým balíčkem odpovídá kontextu IG. R5 zdrojový
balíček v R4 manifestu odmítne. Tato kontrola se netýká čísla verze samotného
CodeSystemu: například THO ActCode `11.0.0` je platným R4 zdrojem, pokud je
distribuován v odpovídajícím R4 balíčku.

## THO: tři nezávislé verze

| Údaj | Příklad | Význam |
| --- | --- | --- |
| Vydání THO | `7.5.0` | Vydání distribuční sady terminologií |
| FHIR formát balíčku | `hl7.terminology.r4` / `hl7.terminology.r5` | Reprezentace zdrojů pro danou verzi FHIR |
| Verze číselníku | ActCode `11.0.0` | Vlastní verze konkrétní terminologie |

V lokální cache obsahují THO `7.3.0` i `7.5.0` ActCode `11.0.0`.
R4 i R5 varianta THO `7.5.0` obsahují stejnou canonical URL a stejnou verzi
ActCode `11.0.0`. Nové vydání THO ani jiný FHIR formát tedy samo o sobě
neznamená jinou verzi všech číselníků.

Živé nativní dotazy na `tx.fhir.org`, bez předaných testovacích zdrojů:

| Číselník | `/r4` | `/r5` |
| --- | --- | --- |
| FHIR AdministrativeGender | `4.0.1` | `5.0.0` |
| THO V3 ActCode | `11.0.0` | `11.0.0` |

[Výsledky dotazů](versioned-supplement-native-probe.json),
[oficiální distribuce THO](https://terminology.hl7.org/en/downloads.html).
Endpoint určuje FHIR API a kontext. Není obecným filtrem vyžadujícím stejné
číslo vlastní verze všech terminologií.

## Více verzí v R4

Více supplementů má smysl pro různé verze téhož číselníku, které skutečně
potřebují R4 IG a jejich instance. Například původní explicitně používaná
verze THO číselníku a jeho novější podporovaná verze mohou být relevantní
v témže R4 prostředí. Každý supplement pak dostane vlastní identitu a přesné
`supplements = URL|verze`. Shodné překlady lze převzít po kontrole významových
vlastností a konceptů; změněné zdroje potřebují samostatnou revizi překladu.

Generátor toto rozhraní zachovává, ale vhodný víceverzový THO pilot ještě
nebyl vybrán. Nevybíráme nejnovější definici z R5 core pro každý R4 číselník.
R5 core překlady patří do samostatně vymezeného R5 jazykového balíčku.

## Kontroly a příkazy

```sh
python3 script/generate_versioned_supplements.py --check
python3 -m unittest discover -s script -p 'test_*.py'
python3 script/verify_versioned_supplements_tx.py \
  --server https://tx.fhir.org/r4 \
  --work /private/tmp/czech-corrected-r4-supplement-tx
```

Kontrolováno 29 regresními testy včetně odmítnutí zdroje z jiného FHIR kontextu.
Čtyři živé kontroly opraveného R4 manifestu prošly: `$lookup`, `$expand`,
`$validate-code` a expanze bez explicitní verze. Neinstalují žádné zdroje
na server. [Výsledky](versioned-supplement-tx-verification.json).

Tento krok nepřidává nový distribuovaný supplement. Očekávaný počet zůstává
115, stejně jako v posledním dokončeném archivu. Nový IG build nebyl spuštěn.
