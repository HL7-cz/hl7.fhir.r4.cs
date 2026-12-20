# Archiv experimentu AdministrativeGender napříč FHIR R4 a R5

Historický experiment z 2026-12-14. Není součástí publikačních vstupů.

Předáním definic AdministrativeGender `4.0.1` a `5.0.0` v `tx-resource` do
R4 endpointu se podařilo ověřit technické párování supplementů podle verze.
Deset testů prošlo, ale zvolený rozsah byl nesprávný pro R4 jazykový balíček:
verze `5.0.0` patří do R5 core a běžný R5 endpoint ji nabízí ve svém kontextu.

Proto byl experimentální JSON přesunut z `input/resources` sem a odstraněn
jeho odkaz v IG i cíl v aktivním manifestu. Původní manifest a výsledky jsou
uchovány jako doklad experimentu, nikoli jako současné release požadavky.

[Aktuální rozsah a odlišení THO](../../MULTI-VERSION-SUPPLEMENTS.md).
