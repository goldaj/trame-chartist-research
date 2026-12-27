# Objectif continu contre classification de direction J+1

Protocole avant fit c7cd252c2f302d06ccafa50c24bf21d1403b123d. 90 ajustements (3 alphabets LAST/BAG/WORD ×5 objectifs ×6 fenêtres), deux replays identiques et mêmes labels binaires/évaluation BA. Rendements continus utilisés seulement en TRAIN. Pas de probabilité imputée à la moyenne, ni de métrique financière.

| Fenêtre | LAST CLASS | BAL-MEAN | BAL-CLIP | RAW-MEAN | BAL-MEDIAN |
|---|---:|---:|---:|---:|---:|
| 2015–2015 | 44,059 % | 44,059 % | 50,000 % | 50,000 % | 44,059 % |
| 2016–2016 | 53,068 % | 46,932 % | 50,000 % | 50,000 % | 53,068 % |
| 2017–2017 | 46,597 % | 53,403 % | 50,000 % | 50,000 % | 46,597 % |
| 2018–2018 | 55,632 % | 44,368 % | 50,000 % | 50,000 % | 55,632 % |
| 2019–2019 | 51,005 % | 48,995 % | 50,000 % | 50,000 % | 51,005 % |
| 2020–2021 | 57,362 % | 42,638 % | 50,000 % | 50,000 % | 57,362 % |

**18/18 comparaisons BAL-MEDIAN vs CLASS donnent exactement les mêmes décisions**, y compris les TRAIN qui contiennent des rendements nuls. Le signe de la médiane équilibrée est déterminé par la masse positive vs non-positive : même risque de classification à seuil zéro, sous ce choix de quantile et ce prior. La moyenne équilibrée, elle, tient compte de l'amplitude : LAST inverse intégralement CLASS dans cinq des six fenêtres, reproduisant les inversions du pilote LARGE. 2020/21 BAL-MEAN 42,638 % vs CLASS 57,362 %, borne −21,012 pp ; BAL-CLIP/RAW-MEAN 50 % sur chacune des six fenêtres. Ainsi optimiser une espérance de mouvement peut apprendre l'orientation opposée au risque directionnel demandé, sans aucun changement de cible dans l'évaluation. BAG/WORD : aucune amélioration de BA transportée avec borne positive contre CLASS apparié. En 2017 RAW-MEAN BAG 52,837 % vs47,288, borne +1,690 pp mais 2020/21 50,098 vs50,398. Pas d'optimisation après résultat. TWIN gelé non apparié, réserve fermée, aucune promotion. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
