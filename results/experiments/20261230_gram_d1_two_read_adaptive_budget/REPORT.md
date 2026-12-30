# GRAM D1 · Deux lectures adaptatives d'amplitude à budget fixe

**Résultat négatif.** La seconde lecture déclenchée par le premier signe opposé ne bat pas de façon robuste les lectures à dates fixes, le témoin d'âge ou les témoins prédictifs. Le gain de certification dans les jeux synthétiques du 14 décembre n'est pas transféré à cette prévision.

[Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_d1_extreme_pair_lag/REPORT.md). Préenregistrement `f5f586d626f356bdc5f0ba171f089c27805d7491`. 12/12 BA LAST/COUNT exactes ; 6 561 mots synthétiques, 116 préfixes, deux exécutions V8 identiques (12331/12791 ms, FNV64 `f34ebbd207d732aa`). 6 363/6 561 choix de seconde lecture diffèrent entre OPP et SAME, 4 118/6 561 lectures OPP trouvent un signe opposé ; invariant aux amplitudes non choisies, à l'échelle et au suffixe après choix. 60 nouveaux objets dont témoins, 72 évaluations/rejeux.

| Bras (2020–21) | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Double soutien /731 | Plafond double soutien % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — |
| OPP | 48,589 | -11,433 | -7,339 | 731 | 57,565 |
| SAME | 50,326 | -11,637 | -6,158 | 731 | 57,362 |
| EARLY | 46,741 | -15,728 | -9,914 | 731 | 57,488 |
| LATE | 46,514 | -16,627 | -11,105 | 731 | 57,362 |
| MID | 45,215 | -17,106 | -11,446 | 731 | 57,362 |
| OPP-SIGN | 48,328 | -13,938 | -8,348 | 727 | 57,362 |
| OPP-AGE | 55,052 | -3,674 | -1,670 | 714 | 57,362 |
| OPP-ROT | 53,630 | -6,660 | -2,534 | 731 | 57,362 |
| OPP-LAG7 | 48,524 | -12,909 | -7,902 | 731 | 57,362 |
| ALL8 | 49,904 | -11,864 | -6,218 | 731 | 57,466 |

- OPP 48,589 %, 66 réparations contre 129 dégradations ; borne −11,433 pt vs LAST. Les 18 comparaisons OPP aux trois lectures fixes sur six fenêtres ont toutes une borne négative ; aucun avantage sur SAME, SIGN ou AGE non plus. Le soutien TRAIN est complet en 2020–21, donc pas de gain masqué par le repli.
- OPP-AGE 55,052 % fait mieux que OPP (borne +3,723 pt), 19R/37D vs LAST. Le placebo ROT fait 53,630 % (borne +2,239 vs OPP). L'âge de la lecture explique davantage de variation que son rapport d'amplitudes ici, mais aucun de ces bras ne bat LAST de façon robuste.
- SAME en 2018 58,931 %, borne +3,123 vs COUNT, −0,810 vs LAST ; même plafond double soutien, pas de transport en 2020–21 (50,326 %). OPP-SIGN 2019 55,028 % seul des 60 objets à borne positive vs LAST et COUNT, non transféré (48,328 %). Sept bornes positives LAST, aucune BA >=60 %, plafond double soutien maximal 58,931 %. ALL8 hors budget n'améliore pas le résultat récent.

L'accès aux huit signes est accordé dans tous les bras ; les politiques OPP/SAME ne consultent les amplitudes qu'après le choix. ROT est un placebo construit à la clôture du mot, pas une politique séquentielle. Aucune affirmation sur le coût réel des observations du marché. Aucun réajustement, aucune promotion, réserve fermée.
