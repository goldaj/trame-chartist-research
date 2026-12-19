# Le filtre Litecoin ne retrouve pas les hausses ratées de TWIN
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 719 dates TRAIN, limite de 35 changements à l'ajustement, test strictement apparié sur 731 jours BTC/USD et mêmes labels. Seuil gelé avant 2020/21 ; les décisions hors filtre sont inchangées.

| Règle | Balanced accuracy | Corrections utiles / changements |
|---|---:|---:|
| TWIN | 56,32 % | — |
| Marge TWIN seule | 55,72 % | 12 / 26 |
| Avec force relative LTC | 55,82 % | 14 / 29 |
| Avec force relative LTC retardée de sept jours | 55,70 % | 13 / 28 |

La précision effective est **48,3 %**, à 4,0 % de couverture, contre un besoin d'environ [92 % à 5 %](../20261219_meta_directional_repair_budget/REPORT.md) pour viser 60 % dans cette direction. Le filtre fait légèrement mieux que les autres filtres mais encore moins bien que TWIN (−0,49 point, borne −1,66). Ne pas retoucher sa couverture ou le promouvoir ; aucune réserve.
Double rejeu identique : `0914731652e0b86f7fed7c6e8c0794e982a3ba828cd818c601e8e76cb4e7f895`. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 LTC_2018_21 TWIN.npz`.