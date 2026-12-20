# Verzování a zdrojový základ českého jazykového balíčku

Platí pro `hl7.fhir.r4.cs`. Aktualizováno 2026-12-14.

Každé vydání jazykového balíčku představuje neměnnou, ověřenou sadu českých
překladů nad konkrétními zdrojovými definicemi. Různé číselníky mohou mít
různá čísla verzí. Rozhodující je jejich výslovný výběr, doložená kompatibilita
a reprodukovatelnost vydání.

Verze `0.1.0` je pracovní sestavení připravovaného prvního vydání. Tento
dokument popisuje postup; nepotvrzuje dokončení migrace ani schválení všech
navržených zdrojových verzí.

## Význam jednotlivých verzí

| Údaj | Příklad | Význam |
| --- | --- | --- |
| Verze jazykového balíčku | `hl7.fhir.r4.cs#0.1.0` | Vydání celé sady českých překladů. |
| Verze zdrojového balíčku | `hl7.terminology.r4#7.5.0` | Distribuce původních definic. |
| Verze původního číselníku | AdministrativeGender `4.0.1`, ActCode `11.0.0` | Verze konkrétní terminologie; nemusí odpovídat číslu balíčku. |
| Verze supplementu | `CodeSystem.version = 0.1.0` | Verze českého doplňku; pro supplementy tohoto projektu ji sjednocujeme s verzí language packu. |
| Cíl supplementu | `CodeSystem.supplements = canonical-url\|version` | Přesná identita doplňované terminologie. |

Jedno vydání může zahrnout překlad AdministrativeGender `4.0.1` z R4 core
a ActCode `11.0.0` z THO `7.5.0`. Nejde o směšování vydání language packu.
Tento příklad nepotvrzuje dokončení obou překladů v aktuálním sestavení.

Část `r4` v ID balíčku neznamená, že všechny zdrojové číselníky musí mít
verzi `4.0.1`. Číselníky HL7 V2 a V3 reprezentované jako FHIR R4 CodeSystem
mohou být součástí tohoto balíčku.

## Více podporovaných verzí stejného číselníku

Jedno vydání balíčku může současně obsahovat supplementy pro více verzí
stejného číselníku. Podporovaný rozsah zahrnuje verze vyžadované FHIR R4
nebo vydanými českými IG a nejnovější vydané verze, které jsme výslovně
ověřili. Nejde o automatickou podporu všech historických či budoucích verzí.

Každý supplement má přesné `supplements = URL|verze` a vlastní ID,
canonical URL a OID. Existující identity se kvůli rozšíření nepřejmenovávají.
Vlastní verze všech supplementů se nadále řídí vydáním jazykového balíčku.
Nové vydání má zachovat podporu dříve deklarovaných verzí; její odebrání je
výslovná změna kompatibility, nikoli vedlejší účinek aktualizace zdroje.

Společný překlad se automaticky převezme jen při přesné shodě významových
vlastností a konceptů. Při změnách se použije samostatně revidovaný překlad
pro cílovou verzi. Výběr verze serverem a dostupnost překladu jsou samostatné
otázky: supplement pro jednu verzi se nepřenáší na jinou pouze kvůli stejným kódům.

[Manifest AdministrativeGender](../translation-manifest.json) ponechává pouze
R4 core `4.0.1`. Verze `5.0.0` patří do R5 core a do tohoto balíčku se nepřidává.
Vhodný víceverzový příklad je třeba vybrat mezi terminologiemi skutečně
používanými v R4, například THO. FHIR verze distribučního balíčku THO se nesmí
zaměňovat s vlastní verzí jeho číselníků. [Podrobnosti](MULTI-VERSION-SUPPLEMENTS.md).

## Zdrojový základ připravovaného prvního vydání

| Zdroj | Základ |
| --- | --- |
| FHIR core | `hl7.fhir.r4.core#4.0.1` |
| HL7 Terminology | `hl7.terminology.r4#7.5.0` |
| České názvy jazyků a zemí | Unicode CLDR `48.0.0` |

Tyto zdroje již projekt používá. Existující přeložené PO vstupy mají přesné
připnutí; jazyková revize a rozšíření podporovaných verzí jsou samostatné kroky.
R5 core není zdrojem tohoto R4 manifestu. Pro THO se používá jeho R4
distribuce; vlastní verze číselníku je evidována nezávisle. Podrobnosti jsou
v [matici verzí](language-pack-version-matrix.csv) a
[návrhu migračního základu](CZ-R4-TERMINOLOGY-BASELINE.md).

Supplementy IPS a DICOM zůstávají mimo `hl7.fhir.r4.cs` a při tomto přesunu
se nevyjímají z dosavadní distribuce. Jejich verzování a správa jsou oddělené.

Technické závislosti na rozšířeních a nástrojích nesmějí změnit zdroj překladu
jen kvůli shodnému resource ID. Po aktualizaci těchto závislostí nebo Publisheru
se ověří skutečné cíle výsledných supplementů.

BCP 47 a ISO 3166 jsou externí systémy. Pokud poskytovatel pro daný rozsah
nepoužívá konkrétní verzi CodeSystem, jejich supplementy mohou mít cíl bez
verze. CLDR je zdroj českých textů, nikoli verze systémů `urn:ietf:bcp:47`
nebo `urn:iso:std:iso:3166`. Výjimka musí být evidována a ověřena na serveru.

## Evidence zdrojů vydání

Pro každý skutečně distribuovaný supplement se eviduje:

- canonical URL a verze původního číselníku;
- zdrojový balíček a jeho přesná verze, případně vydání externího zdroje;
- vstupní překladový soubor;
- ID, canonical URL, verze a OID supplementu;
- stav kontroly českých názvů a definic;
- zdůvodnění případného cíle bez verze.

`translations/sources.csv` obsahuje i dosud nepřeložené kandidáty. Publisher
podle něj zdroj nevybírá a soubor sám nedokládá obsah výsledného archivu.
Soupis vydání se musí porovnat s `package.tgz`; připojí se jeho SHA-256,
zdrojový Git commit/tag a identita použitého Publisheru. Úplný zmrazený soupis
prvního vydání zatím není dokončen.

Matice v `docs/` je analytický podklad. Kontrolované připínání může její
zdrojové volby převzít výslovným argumentem `--source-matrix`; Publisher
matici sám nečte. Při použití auditu se ověří hash balíčku v podpůrném
inventáři. Výsledek kontroly starého sestavení není dokladem správnosti nového.

## Připnutí zdroje překladu

Používaný upravený Publisher podporuje anotaci `fhir:sourceCanonical`.
AdministrativeGender má v PO souboru:

```po
#. fhir:sourceCanonical: http://hl7.org/fhir/administrative-gender|4.0.1
```

Zdrojový balíček se eviduje samostatně jako `hl7.fhir.r4.core#4.0.1`.
Anotace neobsahuje ID balíčku. Publisher podle ní hledá přesnou canonical URL
a verzi a kontroluje také typ a ID zdroje. Nedostupný nebo neodpovídající
explicitní zdroj ukončí build chybou.

Postup při doplnění nebo změně připnutí:

1. Vybrat konkrétní definici z určeného balíčku a ověřit URL, verzi, ID a kódy.
2. Porovnat `msgctxt` a `msgid` překladu s anglickým zdrojem. Změněné texty
   zkontrolovat; samotné přepsání čísla verze nepřevádí překlad na jiný zdroj.
3. Anotaci vložit do pracovního PO v `translations/cs` a zachovat ji v kopii
   v `input/translations/cs`, kterou Publisher skutečně načítá.
4. Buildem ověřit cíl `supplements`, české texty a zachování OID ve výsledném
   `package.tgz`.

`prepare_translations.py` přidává anotaci novým souborům, ale neprázdné PO
zachovává. Jeho opakované spuštění nedoplní připnutí do existujících překladů.
Výběr zdrojů v přípravném skriptu, inventář a anotace existujících souborů
se musí udržovat ve vzájemném souladu.

Existující přeložené soubory lze ověřit režimem `--pin-existing`.
S `--source-matrix` se použijí přezkoumaná pole `proposed_source` a
`proposed_version`, bez tohoto argumentu volby z inventáře `sources.csv`.
Režim mění pouze anotace v odpovídajících souborech, nikoli texty překladů,
inventář ani pravidla generování nových souborů. Obě existující kopie se
ověří před úpravou kterékoli z nich. Rozdíly a nepodporované případy zůstávají
beze změny v JSON zprávě. Zdrojová volba v této zprávě dokládá výsledek
kontrolovaného připnutí; samotný kandidátní inventář ji nenahrazuje.

Postup a příkazy jsou v [README](../README.md#checking-and-pinning-existing-translations).
Skript při zbývajících případech k revizi vrací stav `1`, i když ostatní
bezpečné změny provedl. První hromadný běh připnul 44 dvojic a další dvě
už byly připnuté. Následná [revize 28 případů](source-pinning-decisions.json)
ověřila jejich původní zdroje R4 a připnula i tyto soubory. Celkem je připnuto
123 pracovních překladů, z nich 113 je v publikovaném vstupu.
Po původním připnutí byly doplněny překlady z tx-terminology a soubory
`o*`, `p*`, `name*`; jejich sestavení provede uživatel. Aktuální
[zpráva](source-pinning-report.json) dokládá opakovaný běh bez dalších změn
a bez případů k dořešení. Nepřeložené soubory ani pracovní překlady se
automaticky nepublikují.

Anotace je lokální rozšíření Publisheru, nikoli standardní funkce PO. Externí
konvertory ji nemusí zachovat. Podporu je potřeba ověřit také při aktualizaci
Publisheru. Formáty JSON a XLIFF popisuje
[README](../README.md#preparing-translation-sources).

AdministrativeGender byl připnut na `4.0.1` v obou PO souborech a ověřen
buildem proti `tx.fhir.org/r4`. Tuto verzi explicitně používá český CZ Core
ValueSet. Ostatní zdroje se připínají podle ověřené matice.

## Nová vydání

Každá změna distribuovaného obsahu po publikaci vyžaduje nové vydání.
Publikovaný archiv se nepřepisuje pod stejným ID a verzí. Projekt používá
následující pravidla pro volbu nového čísla:

| Změna | Od verze 1.0.0 |
| --- | --- |
| Oprava textu při zachování významu, rozsahu a cílových terminologií | Patch, například `1.0.0` → `1.0.1`. |
| Nové překlady nebo další zdroje při zachování dosavadní podpory | Minor, například `1.0.0` → `1.1.0`. |
| Odstranění podpory, změna canonical URL nebo nahrazení cílové verze bez zachování kompatibility | Major, například `1.0.0` → `2.0.0`. |

U verzí `0.x` vyjadřuje nekompatibilní změnu druhé číslo (`0.1.0` → `0.2.0`),
slučitelnou opravu třetí číslo. Rozšíření rozsahu se před stabilním vydáním
plánuje jako nové `0.x` vydání a popisuje v přehledu změn. Změny preferovaných
českých názvů se posuzují podle dopadu na konzumenty, ne jen velikosti úpravy.

Nové vydání zdrojového balíčku neznamená automaticky novou verzi každého
CodeSystem. Při přijetí nového zdrojového základu se porovnají konkrétní
definice, zkontrolují překlady a dopad do IG a vydá nová verze language packu
s novým soupisem zdrojů.

Překlady FHIR R5 core se řeší samostatným balíčkem pro R5. Existence endpointu
`/r5` sama neznamená, že všechny terminologie na serveru mají verzi `5.0.0`.

## Použití v dalších IG a na TX serverech

Vydaná IG připínají konkrétní vydání language packu a jeho závislostí.
Release konfigurace nepoužívá `current`, `dev` ani neurčenou nejnovější verzi.
Po zveřejnění a ověření prvního vydání může SUSHI například obsahovat:

```yaml
dependencies:
  hl7.fhir.r4.cs: 0.1.0
```

Příklad nepotvrzuje, že je `0.1.0` již veřejně dostupná nebo připravená
k vydání. Závislost nezmění explicitní `compose.include.version` ve ValueSetu
ani jeho odkaz na starý supplement. Obě vazby se kontrolují při migraci,
stejně jako celá vyřešená tranzitivní sada balíčků.

TX server se instaluje ze stejného konkrétního archivu s ověřeným kontrolním
součtem. Kontrolují se české výsledky `$lookup`, `$expand` a `$validate-code`
pro podporované zdrojové verze a skutečné použití supplementu. Zveřejnění
balíčku ani závislost v IG nezaručují jeho instalaci na serveru.

Staré publikované balíčky a canonical URL zůstávají dostupné pro starší IG.
Jejich aktivní podpora na TX serveru se stanoví samostatně. Staré supplementy
se z nového terminologického balíčku a aktivní knihovny serveru vyřazují až
po ověření náhrad a aktualizaci všech známých přímých odkazů.

## Kontrola před publikací

1. Uzavřít výběr zdrojových verzí a kontrolu překladů; zdůvodnit výjimky.
2. Sladit verzi IG a manifestu, verze supplementů a přehled změn. Ověřit
   přesné závislosti v konečném `package/package.json`.
3. Porovnat soupis zdrojů s archivem: žádné nečekané chybějící supplementy,
   prázdné výstupy, duplicitní cíle či jiné zdrojové verze.
4. Uchovat a verzovat `input/oids.ini`. Oprava překladu nebo nové vydání
   samo o sobě nemění identitu supplementu ani jeho OID.
5. Zaznamenat validaci, nevyřešené QA nálezy a jejich posouzení. Úspěšné
   vytvoření archivu samo nepotvrzuje připravenost k publikaci.
6. Ověřit použití ve vybraných českých R4 IG a na cílovém TX serveru.
7. S vydáním uchovat Git commit/tag, identitu Publisheru, soupis zdrojů,
   archiv, jeho SHA-256 a výsledky kontrol.

## Související podklady

- [Návrh R4 základu a dopad do českých IG](CZ-R4-TERMINOLOGY-BASELINE.md).
- [Přesun původních supplementů](TX-LANGUAGE-MIGRATION.md).
- [Pravidla OID](OID-POLICY.md).
- [HL7: Language Packs](https://build.fhir.org/ig/FHIR/ig-guidance/branches/languages/lang-pack.html).
- [FHIR: Package specification](https://hl7.org/fhir/R5/packages.html).
