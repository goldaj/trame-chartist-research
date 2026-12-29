# Marge ajustée du soutien TRAIN — transport H+1

Protocole fixé à [2829d51f](https://github.com/goldaj/trame-chartist-research/commit/2829d51ff8d678e336fa5cbe0c2a9c6f4d7cdf98). 16 SHA, TRAIN 4 215, CAL 4 416, deux MONITOR 1 335 chacun. 18/18 BA et 16/16 tableaux de paires identiques au parent. 8 281 fixtures de variance, 364 préfixes causaux; deux replays identiques (9,247 et 9,030 s; SHA-256 c721d3c373cd5349cbfb3520f29f79833d64bf1bd0d1d04391af4a4ea3bc9179). 146 scores =18 décodeurs +128 sélecteurs, 16 plafonds de paires. Aucun accès réserve 2022–2026. Variance proxy sur les comptes TRAIN, pas incertitude temporelle indépendante.

| MONITOR | Donneur | GLOBAL | RAW | Z | SUPPORT | Z-LAG7 | Z-INVERSE | Z-ONLY | RAW-ONLY | Désaccords | États Z/RAW différents | Décisions Z/RAW différentes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | COUNT8 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 55.268 | 4 | 4 | 0 |
| 2019AugSep | LAG7 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 0 | 0 | 0 |
| 2019AugSep | CLOSELOC | 54.954 | 54.859 | 54.954 | 54.954 | 54.954 | 53.809 | 54.954 | 54.859 | 272 | 116 | 116 |
| 2019AugSep | BODY | 54.388 | 54.388 | 54.388 | 54.388 | 54.388 | 54.954 | 54.954 | 54.767 | 83 | 40 | 0 |
| 2019AugSep | GAP | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 51.404 | 54.954 | 55.005 | 647 | 53 | 0 |
| 2019AugSep | WICK | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 51.960 | 54.954 | 54.061 | 711 | 88 | 0 |
| 2019AugSep | ACTIVITY | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 49.941 | 54.954 | 55.083 | 676 | 6 | 0 |
| 2019AugSep | RANGE | 54.954 | 54.954 | 54.954 | 54.954 | 54.954 | 50.298 | 54.954 | 55.060 | 660 | 34 | 0 |
| 2019NovDec | COUNT8 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 57.022 | 2 | 2 | 0 |
| 2019NovDec | LAG7 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 0 | 0 | 0 |
| 2019NovDec | CLOSELOC | 57.019 | 56.700 | 57.019 | 57.019 | 57.019 | 57.075 | 57.019 | 56.700 | 251 | 97 | 97 |
| 2019NovDec | BODY | 56.814 | 56.814 | 56.814 | 56.814 | 56.890 | 57.019 | 57.019 | 56.908 | 87 | 40 | 0 |
| 2019NovDec | GAP | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 49.060 | 57.019 | 56.620 | 683 | 39 | 0 |
| 2019NovDec | WICK | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 49.755 | 57.019 | 56.371 | 677 | 76 | 0 |
| 2019NovDec | ACTIVITY | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 49.798 | 57.019 | 56.707 | 672 | 16 | 0 |
| 2019NovDec | RANGE | 57.019 | 57.019 | 57.019 | 57.019 | 57.019 | 49.198 | 57.019 | 56.540 | 702 | 39 | 0 |

**Résultat négatif.** 6 127 désaccords; 650 états Z/RAW différents, 213 choix différents, 34 états retardés différents (les débuts sans état comptent), zéro état Z/SUPPORT différent et zéro égalité sur les désaccords. Le support domine donc ici le classement des marges normalisées, au sens où leurs états observés coïncident, pas une identité universelle. Z et SUPPORT sont également identiques pour les décisions testées. CLOSELOC est le seul donneur pour lequel Z change les décisions RAW (116 et 97), mais il revient exactement à LAST (54,954% et 57,019%). RAW 54,859%/56,700% avec 56R/60D puis 46R/51D. Les bornes Z−RAW restent négatives (−1,222 et −0,737 pp). BODY seul active la porte Z, 54,388/56,814%, bornes vs LAST −1,610/−1,230 pp. COUNT8 RAW-ONLY 55,268% et 57,022% repose sur seulement 4 et 2 désaccords; pas de promotion. LAG7 identique LAST. Z ne présente aucune borne strictement positive vs tous six contrôles en même temps (0/16). Aucun transport ni 60% confirmé.

**Implication.** Cesser de transformer uniquement les marges de ces mêmes têtes. Introduire un état apportant une information distincte au sein d'une direction LAST et vérifier sur CAL sa capacité et sa couverture avant d'évaluer, plutôt que d'ajuster les seuils à ces fenêtres. Le fichier METRICS.json contient les comparaisons appariées, réparations, dommages, bornes et tableaux de CAL, pas les séries brutes.
