# Transport horaire de la couverture minimale des transitions

[Protocole avant fit](PROTOCOL.md), 7688b54d9d8cd4de8d0f2a3bd99dfac2ca8010d1. Les sept clés du lot D1 sont conservées exactement, sans réglage sur DEV. 16 fichiers SHA vérifiés, 8 742 origines TRAIN 2018, 1 446 + 1 446 origines exploratoires 2019 août–septembre / novembre–décembre. Écart 18 h vérifié pour origine et réponse, aucune traversée d’un trou. 65 536 fixtures binaires, histogramme et 60 344 fermetures identiques au JS du lot D1. Les 14 évaluations sont appariées, budget <60 s, même bootstrap 24 h par fenêtre. Pas de réserve 2022–26.

| Fenêtre | Fermetures | Clé | BA % | Borne vs LAST pp | Borne vs CLOCK pp | Borne vs COUNT pp | Répare / détériore vs LAST |
|---|---:|---|---:|---:|---:|---:|---:|
| 2019AugSep | 1320 / 1446 | LAST | 54.976 | 0.000 | 0.000 | -0.055 | 0 / 0 |
| 2019AugSep | 1320 / 1446 | CLOCK | 54.976 | 0.000 | 0.000 | -0.055 | 0 / 0 |
| 2019AugSep | 1320 / 1446 | EDGE | 54.298 | -1.683 | -1.683 | -1.095 | 34 / 43 |
| 2019AugSep | 1320 / 1446 | COUNT | 54.393 | -1.227 | -1.227 | 0.000 | 17 / 24 |
| 2019AugSep | 1320 / 1446 | FIX8 | 54.976 | 0.000 | 0.000 | -0.055 | 0 / 0 |
| 2019AugSep | 1320 / 1446 | LAG | 55.152 | -0.399 | -0.399 | -0.059 | 18 / 15 |
| 2019AugSep | 1320 / 1446 | MASK | 54.565 | -0.986 | -0.986 | -0.230 | 11 / 16 |
| 2019NovDec | 1373 / 1446 | LAST | 56.922 | 0.000 | 0.000 | -0.029 | 0 / 0 |
| 2019NovDec | 1373 / 1446 | CLOCK | 56.922 | 0.000 | 0.000 | -0.029 | 0 / 0 |
| 2019NovDec | 1373 / 1446 | EDGE | 58.147 | 0.478 | 0.478 | 0.732 | 40 / 22 |
| 2019NovDec | 1373 / 1446 | COUNT | 56.488 | -0.940 | -0.940 | 0.000 | 9 / 15 |
| 2019NovDec | 1373 / 1446 | FIX8 | 56.922 | 0.000 | 0.000 | -0.029 | 0 / 0 |
| 2019NovDec | 1373 / 1446 | LAG | 56.213 | -1.283 | -1.283 | -1.039 | 6 / 16 |
| 2019NovDec | 1373 / 1446 | MASK | 57.054 | -0.184 | -0.184 | 0.216 | 5 / 3 |

## Interprétation

Novembre–décembre : EDGE 58,147 % vs LAST/CLOCK/FIX8 56,922 %, +1,225 pp, 40 réparations / 22 nuisances, borne +0,478 pp ; borne +0,732 contre COUNT et +1,035 contre LAG. La durée CLOCK seule ne change aucune direction ; le contenu de bord apporte de l'information sur ce lot. En août–septembre, EDGE 54,298 % contre LAST 54,976 % (34 réparations /43 nuisances, borne −1,683 pp), LAG 55,152 % non établi. Le changement de régime exclut toute promotion. La fréquence de clôture varie (1 320 puis 1 373), la fréquence synthétique n'est pas une probabilité marché. CUT gelé 55,308 % est seulement descriptif. Pas de 60 % confirmé et réserve toujours fermée. Suite : diagnostiquer a priori les cellules de bord si justifié par TRAIN, sans chercher de seuil DEV ni changer de référence.