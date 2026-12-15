# BTC H+1 : l'alphabet signé ne transfère pas le gain observé à J+1

Même décodeur, mêmes cinq champs, mêmes 17 520 heures ; seule la représentation varie. L'alphabet signé réserve zéro pour les mouvements nuls et sépare les deux signes des rendements et du ratio de volumes. **Aucun bras ne bat CUT**, y compris le témoin continu.

| BA BTC/USD prochaine heure | 2020 | 2021 | 17 520 heures |
|---|---:|---:|---:|
| CUT local | 56,830 % | 53,807 % | 55,308 % |
| Résumé continu | 56,659 % | 53,484 % | 55,059 % |
| 5 symboles globaux | 56,688 % | 53,360 % | 55,014 % |
| 5 symboles signés | 56,716 % | 53,316 % | 55,007 % |
| 9 symboles globaux | 56,694 % | 53,167 % | 54,921 % |
| 9 symboles signés | 56,672 % | 53,214 % | 54,933 % |

Les cinq signés changent 225 décisions face aux cinq globaux avec un écart de **−0,007 point** (IC apparié [−0,167 ; +0,146]). Pour neuf signés : 96 changements et **+0,012 point** (IC [−0,098 ; +0,116]). La préservation du signe ne suffit donc pas sur ce couple représentation/décodeur H+1. Tous les Brier sont un peu plus mauvais que CUT. La référence globale reste 55,714 % sur 43 800 origines.

Empreintes et garde T−2 h, invariance de la représentation à la première barre postérieure et censure de la réserve contrôlées ; aucune prévision individuelle publiée. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
