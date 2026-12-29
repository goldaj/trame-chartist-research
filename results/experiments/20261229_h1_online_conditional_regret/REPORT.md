# H+1 · Le regret en ligne conditionnel ne corrige pas la fragilité des signatures

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). 16 SHA, 4 215 TRAIN et 4 416 CAL, deux fenêtres TEST de 1 335 heures. 364 préfixes et 274 fixtures/contrôles, notamment mutation des labels courants et futurs, sans impact sur la décision présente. Deux replays identiques (SHA-256 agrégat de travail `f624a06340c30dd980840f83c2a2ca554b8115449b000a47aaf96b3ab0dacf65`). Les décodeurs restent figés, seules les corrections observées alimentent l'estimation locale. Délais et trous traités avant toute sélection.

| Bras | Août–septembre BA | Rép./dég. | Borne vs LAST | Novembre–décembre BA | Rép./dég. | Borne vs LAST |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 54,954 % | 0/0 | 0,000 pp | 57,019 % | 0/0 | 0,000 pp |
| EXACT168 | 53,875 % | 53/66 | -2,321 pp | 55,317 % | 39/61 | -2,636 pp |
| HIER | 51,444 % | 125/171 | -5,545 pp | 53,640 % | 63/107 | -4,612 pp |
| COARSE | 51,814 % | 116/159 | -5,030 pp | 54,291 % | 66/102 | -4,077 pp |
| GLOBAL | 53,709 % | 27/44 | -2,530 pp | 57,019 % | 0/0 | 0,000 pp |
| FIXED | 53,057 % | 55/83 | -3,409 pp | 58,077 % | 70/57 | -0,417 pp |
| LAG | 53,711 % | 49/64 | -2,603 pp | 56,134 % | 44/55 | -1,946 pp |
| RAW | 54,348 % | 49/55 | -1,773 pp | 55,972 % | 36/49 | -1,929 pp |
| EXACT24 | 54,954 % | 0/0 | 0,000 pp | 57,019 % | 0/0 | 0,000 pp |
| ROT | 54,068 % | 60/71 | -2,083 pp | 55,452 % | 39/60 | -2,934 pp |

**Primaire négatif.** 321/357 origines avec au moins 12 antécédents exacts admissibles sur 1 335 (813/780 pour HIER/COARSE), 119/100 bascules effectivement effectuées par EXACT168. EXACT24 n'atteint jamais 12 antécédents, donc reproduit LAST. Le témoin ROT modifie les identités historiques sur 887/905 origines tout en conservant LAST et le nombre de votes, et support exact identique ; pas égalité du nombre d'actions. EXACT168 ne le dépasse pas, ni LAST, malgré le score de première fenêtre supérieur au grossier (borne +0,204 pp). Le repli hiérarchique accroît le support mais ajoute davantage d'erreurs. Le bras fixe sur CAL (8 cellules) atteint 58,077 % dans la seconde fenêtre seulement, borne −0,417 pp ; pas de transport.

**Plafonds.** Oracle sur les bascules effectivement proposées par EXACT168 : 58,865 / 59,912 %, même en évitant tous les dégâts. Donc inférieur à60 % dans les deux fenêtres. Oracle de toute opposition 92,454 / 92,100 % ne constitue pas un signal. Ce lot ne valide pas l'estimation locale du regret ; la mise à jour après réponse n'améliore pas automatiquement le prédicteur. Pas de retouche des seuils. Réserve fermée.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py DOSSIER_2018_S1 DOSSIER_2018_T3 DOSSIER_2018_T4 DOSSIER_2019`. 
