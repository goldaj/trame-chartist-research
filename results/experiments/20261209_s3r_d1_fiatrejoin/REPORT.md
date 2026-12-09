# D1-782 · FIATREJOIN

Deux carnets Bitstamp BTC/USD et BTC/EUR divergent, puis retombent d’accord dans le sens du carnet dont la participation était relativement plus élevée. Cette grammaire ferme **68 fois sur 1 096 jours** comparables (6,2 %). Direction **55,496 % vs TWIN 55,103 %** sur ce lot : **+0,392 point** (IC 95 % par blocs mois [−0,282 ; +1,185], 12 décisions changées). Pas de gain établi.

| Même support | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| La réconciliation suit le carnet relativement plus actif | 68 | 55,496 % |
| Part relative retardée de 1 jour | 60 | 55,432 % |
| Réconciliation sans condition de participation | 92 | 55,338 % |
| Elle suit le carnet relativement moins actif | 24 | 55,201 % |
| TWIN | — | 55,103 % |

Avec TWIN inchangé hors support, 54,758 % contre 54,521 % (IC [−0,169 ; +0,744] point). TRAIN long contient 72 fermetures contre seulement 12 avec 2018 seul ; le score minute n'est pas concerné, les deux sources sont quotidiennes. L'augmentation nominale n'est ni une mesure de leadership du carnet EUR ni une validation indépendante (même plateforme et dates). Aucun résultat contre-factuel de change EUR/USD ni conclusion financière.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/fiatrejoin_d1_782.py). Six archives EUR épinglées du lot D1-73 ; cible de direction BTC/USD vérifiée, deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/fiatrejoin_d1_782.py local_fiatrejoin
```
