# H+1 · Transfert du budget de décodage des relations

Protocole avant calcul : `31c7da6f582f1ffdec1ca111d7b4ccf653ba0dce`. 16 SHA,225 couples géométriques, permutation25/25,364 préfixes invariants, 8/8 BA témoins identiques au parent. Deux exécutions CPU 1,152/1,131 s, résultats identiques SHA256 `5cfd2065f833bdf07f0534c39b4087407f0300221474c2dfc33173ac1ec6d87b`.

| DEV | Bras | BA % | Borne Δ LAST pp | Borne Δ COUNT pp | Brier équilibré |
|---|---|---:|---:|---:|---:|
| 2019AugSep | LAST | 54.954 | — | — | — |
| 2019AugSep | COUNT8 | 55.268 | — | — | — |
| 2019AugSep | SIGNED | 54.954 | 0.000 | -0.632 | — |
| 2019AugSep | ABS | 54.954 | 0.000 | -0.632 | — |
| 2019AugSep | JOINT | 54.549 | -2.176 | -2.438 | — |
| 2019AugSep | PERM-JOINT | 54.549 | -2.176 | -2.438 | — |
| 2019AugSep | LINEAR-LAST | 54.954 | 0.000 | -0.632 | 0.247640 |
| 2019AugSep | RAW4 | 55.168 | -1.074 | -1.422 | 0.245802 |
| 2019AugSep | CROSS4 | 55.311 | -0.845 | -1.201 | 0.245852 |
| 2019AugSep | SCALAR | 54.954 | 0.000 | -0.632 | 0.247639 |
| 2019AugSep | PERM-SCALAR | 54.954 | 0.000 | -0.632 | 0.247564 |
| 2019NovDec | LAST | 57.019 | — | — | — |
| 2019NovDec | COUNT8 | 57.022 | — | — | — |
| 2019NovDec | SIGNED | 57.019 | 0.000 | -0.157 | — |
| 2019NovDec | ABS | 57.019 | 0.000 | -0.157 | — |
| 2019NovDec | JOINT | 55.023 | -3.638 | -3.673 | — |
| 2019NovDec | PERM-JOINT | 55.023 | -3.638 | -3.673 | — |
| 2019NovDec | LINEAR-LAST | 57.019 | 0.000 | -0.157 | 0.245188 |
| 2019NovDec | RAW4 | 56.404 | -2.048 | -2.081 | 0.243748 |
| 2019NovDec | CROSS4 | 56.890 | -1.364 | -1.357 | 0.243804 |
| 2019NovDec | SCALAR | 57.019 | 0.000 | -0.157 | 0.245188 |
| 2019NovDec | PERM-SCALAR | 57.019 | 0.000 | -0.157 | 0.245247 |

**JOINT = PERM-JOINT exactement pour les 2 670 décisions**, 16/25 mots observés dans chacun des deux lots ; support TRAIN et double TRAIN/CAL 1330/1335. Plafond double 57,360 puis58,666%, inférieur à60. Dans le lot récent, JOINT55,023% vs LAST57,019% (93 réparations,122 dégradations, par classe 17R/100D et76R/22D). Le changement du numéro de code scalaire ne change aucune direction ici, contrairement au J+1 ; tous deux sont alias LAST, mais Brier varie. RAW4 et CROSS4 à six coefficients sont directement comparables : août-septembre CROSS55,311 vs RAW55,168 (10R9D, borne −0,411pp) ; novembre-décembre CROSS56,890 vs RAW56,404 (17R11D, borne −0,190pp), en deçà de LAST/COUNT, Brier légèrement pire que RAW4. Aucun des 14 autres scores n'a de borne positive vs LAST ou COUNT, aucun >=60%. Six alias LINEAR-LAST/SCALAR/PERM-SCALAR; permutation JOINT double les observations, pas les preuves. Les gains probabilistes modestes ne suffisent pas à changer la décision de manière robuste.

22 évaluations/rejeux, dont8 témoins et14 autres, aucun candidat promu. Réserve fermée. Rejeu : `python check.py <racine jan–juin2018> <racine juil–sept2018> <racine oct–déc2018> <racine 2019>` ; SHA fournis, pas de prix, poids ni décisions individuelles publiés.
