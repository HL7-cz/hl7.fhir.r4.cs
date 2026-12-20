Čeština je výchozím jazykem této příručky. Anglické stránky jsou jejími překlady a popisují stejný český jazykový balíček.

Překlady stránek a rozhraní webu jsou spravovány odděleně od českých názvů a definic obsažených v terminologických supplementech. Volba anglické verze webu nemění jazyk překladů poskytovaných balíčkem.

### Verze balíčku a zdrojových číselníků

Každé vydání `hl7.fhir.r4.cs` představuje konkrétní sadu českých překladů
nad určenými verzemi původních číselníků. Verze balíčku označuje celou tuto
sadu. Jednotlivé číselníky mají vlastní verzování a jejich čísla se nemusí
shodovat mezi sebou ani s verzí jazykového balíčku.

Zdrojem jsou FHIR R4 core `4.0.1` a HL7 Terminology `7.5.0`; české názvy
jazyků a zemí vycházejí z CLDR 48. Připravované vydání `0.1.0` dosud nebylo
oficiálně zveřejněno a kontrola všech zdrojových verzí ještě probíhá.

Balíček je určen pro FHIR R4. AdministrativeGender zde používá definici
`4.0.1` z R4 core; varianta `5.0.0` patří do R5 core. U terminologií THO
je vlastní verze číselníku nezávislá na FHIR formátu jeho distribuce.
Případná podpora více verzí číselníku se posuzuje v rámci R4 použití.
Dostupnost překladu nemění omezení profilu nebo ValueSetu.

Již publikovaný balíček se pod stejným číslem verze nepřepisuje. Opravy
překladů, rozšíření obsahu nebo změna zdrojového základu se zveřejňují jako
nové vydání. Navazující IG mají používat konkrétní vydanou verzi. Při přechodu
se kontroluje také verze číselníku požadovaná jejich ValueSety a případné
přímé odkazy na starší supplementy. Samotné přidání závislosti ani nahrání
balíčku na server tyto odkazy nezmění.

Připomínky k oběma jazykovým verzím a návrhy oprav lze zaznamenat v [repozitáři českého jazykového balíčku](https://github.com/HL7-cz/hl7.fhir.r4.cs/issues). Uveďte stránku, jazyk a navrhovanou opravu.
