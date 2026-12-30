# H1 — Recouvrement signé des intervalles

**Résultat négatif.** Protocole gelé `41417dcb27b4e5d80c083972f80a854c56780687`; 136/136 BA parents reproduites, 12 nouveaux scores, 148 évaluations/rejeux. 16 SHA, calendrier UTC, 364 préfixes, 729 triplets de bougies synthétiques (360/296/344 différences brutes vrai/retard selon les sommes unitaires, invariances validées et cas de largeur nulle vérifiés). Deux exécutions identiques, 20,192 et 20,497 s, SHA-256 `fa4cc69761274cd735f9b45a93907bc481ac989a79fdfba21cb430f11a378575`. Un CPU chacune. L'IoU est le recouvrement par rapport à l'enveloppe, pas à une trajectoire intrabougie. Les témoins utilisent le niveau précédent retardé d'une heure supplémentaire, pas un ordre mélangé ni un budget apparié.

| Fenêtre | LAST | COUNT8 | Bras | BA | Double support | Plafond sur double support | R/D vs LAST | Borne Δ LAST | Borne Δ COUNT | Borne Δ retard |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 | 55,268 | SIGNED-RANGE-IOU | 54,954 | 1301/1335 | 54,954 | 0/0 | +0,000 | -0,632 | -0,925 |
| 2019AugSep | 54,954 | 55,268 | LAG2-RANGE-IOU | 55,255 | 1315/1335 | 55,255 | 24/18 | -0,285 | -0,707 | -0,285 |
| 2019AugSep | 54,954 | 55,268 | SIGNED-BODY-IOU | 54,954 | 1330/1335 | 54,954 | 0/0 | +0,000 | -0,632 | +0,000 |
| 2019AugSep | 54,954 | 55,268 | LAG2-BODY-IOU | 54,954 | 1331/1335 | 54,954 | 0/0 | +0,000 | -0,632 | +0,000 |
| 2019AugSep | 54,954 | 55,268 | SIGNED-IOU-DIFF | 54,954 | 1335/1335 | 55,011 | 0/0 | +0,000 | -0,632 | -0,305 |
| 2019AugSep | 54,954 | 55,268 | LAG2-IOU-DIFF | 54,996 | 1296/1335 | 54,996 | 6/6 | -0,210 | -0,665 | -0,210 |
| 2019NovDec | 57,019 | 57,022 | SIGNED-RANGE-IOU | 57,019 | 1317/1335 | 57,019 | 0/0 | +0,000 | -0,157 | -0,105 |
| 2019NovDec | 57,019 | 57,022 | LAG2-RANGE-IOU | 56,625 | 1327/1335 | 57,019 | 5/10 | -0,880 | -0,900 | -0,880 |
| 2019NovDec | 57,019 | 57,022 | SIGNED-BODY-IOU | 57,019 | 1334/1335 | 57,019 | 0/0 | +0,000 | -0,157 | +0,000 |
| 2019NovDec | 57,019 | 57,022 | LAG2-BODY-IOU | 57,019 | 1329/1335 | 57,019 | 0/0 | +0,000 | -0,157 | +0,000 |
| 2019NovDec | 57,019 | 57,022 | SIGNED-IOU-DIFF | 57,019 | 1335/1335 | 57,195 | 0/0 | +0,000 | -0,157 | +0,000 |
| 2019NovDec | 57,019 | 57,022 | LAG2-IOU-DIFF | 56,875 | 1317/1335 | 57,019 | 1/3 | -0,311 | -0,374 | -0,311 |

Les trois candidats réels produisent **exactement LAST sur les deux fenêtres (2 670 heures chacun)**, malgré des codes non triviaux et un double support 1301–1335/1335. Le témoin corps retardé est lui aussi strictement identique. Huit alias de décision sur douze, pas nécessairement identité de représentation. Seul RANGE retardé change 42 puis 15 directions (24R classe0/18D classe1 puis5R/10D) : le petit gain ancien 55,255 % contre54,954 % n'est pas étayé (borne −0,285 point) et la récente descend à56,625 % contre57,019 %. DIFF retardé change 12 puis 4 directions, sans gain robuste. Maximum du plafond à double support 57,195 % pour DIFF réel sur la fenêtre récente, joué57,019 % (alias). Aucune borne positive LAST ou COUNT8, aucun BA/plafond supporté≥60. Cet essai ne réfute pas toutes les interprétations de recouvrement mais sa décision gelée ne transporte aucun signal additionnel sur ces dates. Pas de nouveau seuil sur ces lots.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_H1_2018_H1 BTC_H1_2018_Q3 BTC_H1_2018_Q4 BTC_H1_2019_NATIVE`. CUT gelé55,308 % uniquement descriptif, non apparié. Réserve fermée.
