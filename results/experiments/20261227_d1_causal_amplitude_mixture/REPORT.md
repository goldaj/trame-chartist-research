# Mélange de grammaires selon amplitude prédite, J+1

Protocole avant fit 77b6a70b6ae3d7a9aacbad75e07398a18920c2e3. 12 fits de tables, 42 évaluations causales et 6 diagnostics ORACLE-G non causaux, 2 replays identiques et 24 identités de loi des probabilités totales testées. NO-INFO reproduit exactement LAST, sans effet d'arrondi. G est le groupe du rendement futur en amplitude, **prévu uniquement** à partir de V pour les bras causaux ; oracle lit G réalisé séparément et n'est pas le meilleur oracle possible.

| Fenêtre | N | BA de G prédit | LAST | DIRECT | MIX | HARD | NO-INFO | LAG-MIX | LAG-DIRECT | ORACLE-G non causal |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 56,713 % | 44,059 % | 44,311 % | 46,546 % | 46,798 % | 44,059 % | 44,059 % | 42,699 % | 54,245 % |
| 2016–2016 | 366 | 62,329 % | 53,068 % | 51,419 % | 51,419 % | 51,419 % | 53,068 % | 49,744 % | 51,493 % | 49,542 % |
| 2017–2017 | 365 | 55,033 % | 46,597 % | 46,980 % | 45,283 % | 45,666 % | 46,597 % | 45,513 % | 46,597 % | 55,078 % |
| 2018–2018 | 365 | 67,019 % | 55,632 % | 56,159 % | 51,614 % | 51,614 % | 55,632 % | 51,066 % | 43,314 % | 46,460 % |
| 2019–2019 | 365 | 60,470 % | 51,005 % | 50,756 % | 50,793 % | 50,793 % | 51,005 % | 49,165 % | 51,005 % | 52,987 % |
| 2020–2021 | 731 | 56,674 % | 57,362 % | 50,173 % | 53,598 % | 53,598 % | 57,362 % | 52,069 % | 55,293 % | 54,637 % |

2020–21 : G prédit 56,674 % en BA, mais MIX/HARD 53,598 % contre LAST 57,362 %, 262 changements, borne −6,769 pp ; DIRECT 50,173 %. MIX bat le témoin LAG-MIX d'une borne descriptive +0,095 pp mais aucun avantage contre LAST. Même ORACLE-G conditionnel figé, qui connaît la future amplitude, donne seulement 54,637 % ; les associations TRAIN ne se transportent donc pas même avec cette information parfaite dans ce modèle. En 2015 et 2017, ORACLE-G améliore descriptivement LAST, mais pas les bras causaux. En 2018, BA de G 67,019 %, MIX 51,614 % vs LAST 55,632 % : prévoir cette amplitude mieux ne garantit pas direction. Le problème est plus que la détection du régime ; la relation conditionnelle elle-même doit se transporter. Pas de preuve d'impossibilité, pas de réoptimisation sur ces dates, ni promotion ou accès réserve, TWIN gelé non apparié. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
