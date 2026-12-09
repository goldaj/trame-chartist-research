# D1-778 · AUCTIONREVERSAL

Les deux quarts d’heure clôturent au centre du même corridor, alors que le côté extérieur qui reçoit la majorité du volume s’inverse. À la minute, ce mot ferme seulement sur **25 des 1 826 jours** (1,4 %). La direction atteint **54,614 %**, contre **54,521 % pour TWIN** : +0,093 point, IC 95 % par blocs mois [−0,222 ; +0,450], seulement huit choix modifiés. Aucun gain établi.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Inversion des zones de volume, clôtures centrales, M1 | 25 | 54,614 % |
| Même règle, M5 | 14 | 54,631 % |
| Inversion sans exiger de clôtures centrales, M1 | 283 | 54,512 % |
| Majorité reste du même côté, clôtures centrales, M1 | 103 | 54,724 % |
| TWIN | — | 54,521 % |

Le volume est affecté à la clôture de la bougie, pas à chacun de ses prix négociés. Changer d’échelle change donc aussi la qualité de ce proxy ; les 25 fermetures ne sont pas un échantillon de confirmation autonome. Le modèle M1 à TRAIN court obtient 54,258 %, au-dessous du repère. Aucune conclusion que l'une des deux résolutions ou l'inversion prédise mieux.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/auctionreversal_d1_778.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/auctionreversal_d1_778.py local_auctionreversal
```
