Tato stránka shrnuje změny českého jazykového balíčku FHIR R4.
Změny rozpracované verze se mohou do jejího vydání dále měnit.

### 0.1.0 – připravované první vydání

Aktualizováno 14. prosince 2026. Tato verze dosud nebyla oficiálně vydána.

#### Překlady a terminologie

- České překlady číselníků FHIR jsou poskytovány jako supplementy původních kódových systémů. Dostupný obsah uvádí [přehled překladů](artifacts.html).
- Doplněn [supplement českých názvů jazyků BCP 47](CodeSystem-bcp47-cs.html). Názvy jazyků používají malé počáteční písmeno v souladu s českým pravopisem.
- Doplněn [supplement českých názvů zemí ISO 3166-1](CodeSystem-iso3166-1-cs.html) pro 249 zemí a území. Obsahuje dvoupísmenné, třípísmenné i číselné kódy (celkem 747 položek). Názvy zemí zachovávají velké počáteční písmeno.
- Názvy jazyků a zemí vycházejí z Unicode CLDR 48.
- Terminologická závislost aktualizována na `hl7.terminology.r4#7.5.0`. Balíček je určen pro FHIR R4 (4.0.1).
- Zdokumentováno verzování celého jazykového balíčku, evidence zdrojových verzí a používání konkrétních vydání v navazujících IG. Zdroj překladu AdministrativeGender je explicitně připnut na verzi `4.0.1`.

- Upřesněno rozlišení FHIR core a verzí THO. AdministrativeGender zachovává R4 definici `4.0.1`; R5 varianta se do tohoto balíčku nepřidává.

#### Publikační příručka

- Vzhled sjednocen s českými publikacemi HL7: logo HL7 ČR a společná modrá paleta.
- Doplněna česká a anglická verze úvodu, navigace a přehledu změn. Čeština zůstává výchozím jazykem; balíček v obou verzích webu poskytuje české překlady.
