# D1-777 · OUTOFVOICE

Apprendre la fusion sur trois années de prévisions hors entraînement (2014–16, **1 096 jours**) met **95,63 %** du poids sur ODDLETTER M5, **4,37 %** sur RETURNLOAD M1 et zéro sur les deux autres voix. Sur les **1 826 jours** MONITOR, la fusion atteint **54,207 %**, exactement la même moyenne équilibrée que la voix seule choisie sur TRAIN. Il reste pourtant **quatre décisions différentes** et des probabilités différentes sur 947 origines. Identité de score n'est pas identité de prévisions.

| Même MONITOR | Direction équilibrée |
|---|---:|
| Fusion apprise hors entraînement | 54,207 % |
| Voix seule choisie en TRAIN (ODDLETTER M5) | 54,207 % |
| Quatre poids égaux | 54,190 % |
| TWIN | 54,521 % |

Le mix améliore nominalement de +0,017 point face aux poids égaux (IC 95 % par blocs mois [−0,746 ; +0,775]), et perd 0,313 point contre TWIN (IC [−1,215 ; +0,552]). Aucun gain établi. Choisir la voix qui semble meilleure en 2017–21 après avoir vu les résultats ne ferait pas un sélecteur causal. Les poids minimisent une erreur de probabilité de TRAIN autour de sa fréquence historique, pas un score de direction basé sur TWIN ; ce changement de point de référence peut jouer.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/outofvoice_d1_777.py). Deux sorties identiques (agrégats et prédictions privées). La comparaison des quatre décisions entre les deux bras se vérifie dans l’archive privée reproduite par la commande. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/outofvoice_d1_777.py local_outofvoice
```
