# D1-776 · ODDLETTER

Un cycle impair de transitions rend impossible une lecture qui alterne deux rôles. La première contradiction donne **1 797 jours fermés**, mais ne diffère du premier triangle que sur **32 jours sur 1 826 (1,8 %)**. Le cycle de cinq arêtes est donc une extension réelle mais rare sur ces données. La direction J+1 atteint **53,732 %**, en dessous de **TWIN 54,521 %** (−0,788 point, IC 95 % par blocs mois [−1,715 ; +0,110], 86 choix modifiés).

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Premier cycle impair, M1 | 1 797 | 53,732 % |
| Premier triangle, M1 | 1 796 | 53,478 % |
| Premier cycle quelconque, M1 | 1 803 | 53,749 % |
| Premier cycle impair, M5 | 477 | 54,207 % |
| TWIN | — | 54,521 % |

Le candidat minute gagne **+0,254 point** contre le triangle (IC [−0,382 ; +0,924]), sans avantage établi. Il ferme en moyenne après 10,0 minutes (25,3 en M5). Passer de 711 à 1 441 jours d’entraînement fait monter le candidat minute de 52,673 % à 53,732 %, encore sous TWIN. La rareté du cycle long invite à ne pas traiter le certificat comme une source abondante de nouvelles formes.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/oddletter_d1_776.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/oddletter_d1_776.py local_oddletter
```
