# Cílové verze terminologií pro české R4 IG

Datum inventury: 2026-12-13. Stav: **inventura a návrh migračního základu**.
Konfigurace závislých IG ani terminologický server nebyly touto inventurou změněny.

Význam verzí, připínání zdrojů a pravidla neměnných vydání stanoví
[pravidla verzování language packu](LANGUAGE-PACK-VERSIONING.md).

Matice a podpůrný inventář rozlišují poslední dokončený build a nově připravené
vstupy čekající na sestavení. Je připnuto 123 pracovních překladů.
Publikovaný vstup obsahuje 113 PO souborů;
dalších deset zůstává pouze pracovních. Všech 28 původně sporných případů bylo
vyřešeno výběrem přesného zdroje R4 core. [Rozhodnutí](source-pinning-decisions.json)
a [aktuální kontrolní zpráva](source-pinning-report.json) dokládají zdrojovou
shodu, nikoli jazykovou revizi všech českých formulací.

[Přehled obsahových změn](CODESYSTEM-TRANSLATION-CHANGES.md) srovnává cílové
verze s předchozím sestavením. Původní porovnání 73 systémů bylo rozšířeno
o deset pracovních překladů a 44 nově přeložených číselníků `o*`, `p*`, `name*`.
## Podklady a rozsah

- [Úplná matice 83 číselníků v CSV](language-pack-version-matrix.csv).
- [Evidence závislostí, vazeb a verzí v JSON](cz-ig-terminology-inventory.json).
- [Předchozí audit přesunu 17 supplementů](TX-LANGUAGE-MIGRATION.md).

Prohlédnuty lokální konfigurace SUSHI ve 14 repozitářích pod `hl7-cz`, jejich
dostupné generované StructureDefinition, ValueSet a supplementy, pevně verzované
české balíčky dostupné v místní FHIR cache a indexy R4 core 4.0.1 a THO 7.3.0/7.5.0.

Pracovní generované zdroje jsou označeny `working-generated`; mohou zaostávat
za zdroji FSH. Pevné balíčky z cache jsou označeny `cached`; jejich přítomnost
sama nedokládá nejnovější veřejně vydanou verzi. Graf lokálních závislostí
určuje dopad změny, nikoli výsledek vyřešení `current` při posledním buildu.
Vazby profilů jsou spojeny s českými ValueSety podle canonical URL; samotné
spojení nedokládá balíčkový kontext. Mezinárodní závislosti a importované
ValueSety nebyly všechny rekurzivně rozvinuty; to patří do následné validace.

## Doporučený základ

| Skupina | Navržený zdroj | Pravidlo |
| --- | --- | --- |
| FHIR core číselníky | `hl7.fhir.r4.core#4.0.1` | Zachovat R4 canonical URL a přesnou verzi zdroje. |
| HL7 Terminology | `hl7.terminology.r4#7.5.0` | Použít verzi CodeSystem z tohoto balíčku; prověřit explicitní vazby českých IG. |
| Zachování původního zdroje R4 | `hl7.fhir.r4.core#4.0.1` | Použít, pokud překlad odpovídá R4 definici a novější THO mění texty, kódy nebo ID; výběr doložit explicitním rozhodnutím. |
| BCP 47 a ISO 3166 | Externí provider, české názvy CLDR 48 | Nepřipínat neexistující verzi CodeSystem podle čísla FHIR. |
| IPS a DICOM | Ponechat mimo `hl7.fhir.r4.cs` | Při této migraci nevyjímat z dosavadní distribuce; zdrojové verze se ověřují samostatně. |

R4 core a THO 7.5.0 jsou již zdroji současného language packu. Nejde tedy
primárně o zvýšení verzí závislostí, ale o jednoznačný výběr správné definice
při přípravě a generování překladů. Inventář `translations/sources.csv`
uvádí 1050 zdrojů z R4 core a 161 z THO. To jsou kandidáti k překladu,
nikoli počty hotových překladů či výsledných supplementů.

Technické závislosti zahrnují také `hl7.fhir.uv.xver-r5.r4#0.1.0` a automaticky
přidaný `hl7.fhir.uv.extensions.r4#5.4.1`. Žádná z těchto závislostí neopravňuje
generátor k záměně cílové terminologie za jinou verzi se shodným ID.

## Porovnání s aktuálním language packem

Evidováno 127 systémů: 66 v posledním dokončeném language packu, 49 nových
vstupů čekajících na sestavení (pět převzatých z tx-terminology a 44 nově
přeložených), deset dalších pracovních překladů a dva samostatně spravované
systémy IPS/DICOM. Ty zůstávají mimo tento balíček. Po sestavení se očekává
115 supplementů; toto číslo dosud není ověřeno na novém výstupu.

| Výsledek | Počet |
| --- | ---: |
| Cílová verze souhlasí s vybraným zdrojem; jazyková revize je samostatná | 66 |
| Připnuto pouze v pracovní složce, nepublikováno | 10 |
| Převzato z tx-terminology, čeká na sestavení | 5 |
| Nově přeloženo `o*`, `p*`, `name*`, čeká na sestavení | 44 |
| IPS a DICOM ponechány mimo balíček | 2 |

Původních 49 rozdílů proti návrhu bylo řešeno připnutím a výslovným
přehodnocením zdroje pro 28 případů. Všech 113 publikovaných PO vstupů nyní
má ověřený cíl; dvě ruční externí terminologie zůstávají bez verze zdroje.

## Původních 17 supplementů

| Původní ID | Původní cílová verze | Cíl v aktuálním language packu | Vybraná verze / umístění |
| --- | --- | --- | --- |
| `absent-unknown-uv-ips-cz` | 1.1.0 | chybí | mimo balíček |
| `administrative-gender-cz` | 4.0.1 | 4.0.1 | 4.0.1 |
| `allergy-intolerance-category-cz` | bez verze | 4.0.1 | 4.0.1 |
| `allergy-intolerance-clinical-cz` | 1.0.1 | 1.0.1 | 1.0.1 |
| `allergy-intolerance-criticality-cz` | 4.0.1 | 4.0.1 | 4.0.1 |
| `allergy-intolerance-type-cz` | 4.0.1 | 4.0.1 | 4.0.1 |
| `allergy-intolerance-verification-cz` | 1.0.1 | 4.0.1 | 4.0.1 |
| `bcp47-cs-supplement` | bez verze | bez verze | bez verze |
| `coverage-selfpay-cz` | 1.0.1 | 1.0.1 | 1.0.1 |
| `dcm-cz` | bez verze | chybí | mimo balíček |
| `iso-3166-cs-supplement` | bez verze | bez verze | bez verze |
| `reaction-event-severity-cz` | 4.0.1 | chybí | 4.0.1 |
| `request-priority-cz` | 4.0.1 | 4.0.1 | 4.0.1 |
| `v2-0131-cz` | 3.0.0 | chybí | 3.0.0 |
| `v3-ActCode-cz` | 11.0.0 | chybí | 11.0.0 |
| `v3-NullFlavor-cz` | 4.0.0 | chybí | 4.0.0 |
| `v3-RoleCode-cz` | bez verze | chybí | 4.0.0 |

## Důležité konkrétní vazby

- **AdministrativeGender:** `hl7.fhir.cz.core#1.0.0` v profilech
  `cz-patient-core` a `cz-patient-base` váže `Patient.gender` povinně na český
  `administrative-gender-cz` ValueSet. Závislost `hl7.fhir.cz.terminology#0.3.0`
  v něm explicitně určuje CodeSystem `4.0.1` a starý český supplement `4.0.1`.
  Zdroj nového supplementu je nyní připnut anotací `fhir:sourceCanonical`
  v obou PO souborech na `4.0.1`; výsledek byl ověřen v `output/package.tgz`
  po buildu proti `tx.fhir.org/r4`. OID i české překlady zůstaly zachované.
  Později je ještě potřeba změnit odkaz ValueSetu na nástupnický supplement.
- **ActCode:** pracovní generovaný `cz-coverage-type` v `tx-terminology`
  obsahuje `10.0.0`, zatímco `terminology`, její pevný balíček `0.3.0`
  a starý supplement používají `11.0.0`. THO 7.3.0 i 7.5.0 obsahují `11.0.0`.
  Doporučený cíl je `11.0.0`; původní připnutí `10.0.0` vyžaduje kontrolu
  použitého výběru kódů, nikoli slepé přepsání čísla verze.
- **DICOM:** zobrazovací IG a jejich pevné balíčky explicitně používají
  `2025.3.20250714`. R4 core obsahuje také příklad se stejnou systémovou URL
  a verzí `01`; ten není automaticky správným produkčním zdrojem.
- **IPS:** v lokálních konfiguracích jsou závislosti `1.1.0`, `2.0.0` a
  `2.0.1`. Původní supplement doplňuje CodeSystem `1.1.0`. Je potřeba
  prohlédnout skutečný CodeSystem v těchto vydáních; čísla verzí IPS balíčku
  a CodeSystem se nesmějí automaticky ztotožnit.

## Dopad do lokálních konfigurací

Tabulka zobrazuje zdrojové konfigurace, nikoli tvrzení o aktuálně publikovaných vydáních.
Znak „—“ znamená, že závislost není uvedena přímo; může být tranzitivní.

| Repozitář | Verze v konfiguraci | CZ Core přímo | CZ Terminology přímo | Zařazení |
| --- | --- | --- | --- | --- |
| `HIE` | 0.0.1 | current | — | zahrnout do kontroly a koordinovaného vydání |
| `amb` | 0.1.0 | current | current | zahrnout do kontroly a koordinovaného vydání |
| `cz-core` | 1.1.0 | — | current | zahrnout do kontroly a koordinovaného vydání |
| `cz-empty` | 0.0.1 | current | — | vzor; neplánovat jako klinické vydání |
| `cz-ems` | 0.1.0 | current | — | zahrnout do kontroly a koordinovaného vydání |
| `hdr` | 0.1.0 | current | current | zahrnout do kontroly a koordinovaného vydání |
| `img-order` | 1.0.0 | 1.0.0 | — | zahrnout do kontroly a koordinovaného vydání |
| `img` | 1.0.0 | 1.0.0 | — | zahrnout do kontroly a koordinovaného vydání |
| `k-order` | 1.0.0 | 1.0.0 | 0.3.0 | zahrnout do kontroly a koordinovaného vydání |
| `lab-order` | 0.0.1 | 1.0.0 | — | zahrnout do kontroly a koordinovaného vydání |
| `lab-report` | 1.0.0 | 1.0.0 | 0.3.0 | zahrnout do kontroly a koordinovaného vydání |
| `ps` | 0.0.1 | current | — | zahrnout do kontroly a koordinovaného vydání |
| `terminology` | 0.4.0 | — | — | zdroj terminologií |
| `tx-terminology` | 1.0.0 | — | — | zdroj terminologií |

Dopad zahrnuje CZ Core a deset navazujících klinických či integračních IG.
Samostatně se upravují oba terminologické repozitáře; `cz-empty` je vzor.
Různé přímé verze mohou vytvořit současné načtení staré i nové terminologie.
Při vydání proto nestačí změnit pouze jeden kořenový IG: je potřeba ověřit
celý skutečně vyřešený graf včetně zahraničních závislostí.

## Doporučené pořadí dalších prací

1. Dokončeno: všechny existující přeložené PO vstupy mají explicitní zdroj.
   Při dalších změnách ověřovat, že `supplements` odpovídá tomuto zdroji;
   samotné `pin-canonicals` ani hledání podle resource ID nestačí.
2. Dokončeno ve vstupech: převzato pět chybějících HL7 překladů. Ověřit nový
   build a provést jazykovou revizi českých názvů a definic z předchozího auditu.
   IPS a DICOM do `hl7.fhir.r4.cs` nepřevádět.
3. V `terminology` i `tx-terminology` sjednotit české ValueSety a přepsat
   explicitní odkazy na nástupnické supplementy. Zachovat canonical URL
   českých ValueSetů, pokud se nemění jejich identita.
4. Připravit pevnou verzi language packu a nové vydání terminology IG.
   Čísla nových vydání zde zatím nejsou přidělena. Nepřepisovat obsah
   existujících publikovaných balíčků pod stejnou verzí.
5. Aktualizovat a validovat CZ Core proti nové terminology a language packu.
6. Aktualizovat navazující IG podle grafu: IG závislé přímo na Core mohou
   postupovat souběžně; HDR čeká také na Lab a Imaging, AMB/EMS/PS mají
   další vazby na HDR. V release konfiguracích nahradit `current` konkrétními
   verzemi a ověřit celou tranzitivní sadu balíčků.
7. Ověřit `$lookup`, `$expand`, `$validate-code`, explicitní supplementy a
   české názvy na TX serveru. Teprve poté vyřadit staré aktivní načtení
   supplementů a dokončit koordinované vydání.

Historické balíčky zůstanou dostupné. Nové vydání závislých IG samo neopraví
závislosti starších publikovaných vydání.
