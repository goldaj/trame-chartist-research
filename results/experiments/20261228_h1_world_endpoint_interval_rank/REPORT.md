# Transport horaire du rang relatif par intervalles multi-actifs

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/9b3d30dbdc6bc2123d5be5253f8318b0ddd68003/results/experiments/20261228_h1_world_endpoint_interval_rank/PROTOCOL.md). 36 évaluations. 1 000 configurations synthétiques ×3 cibles, 729 couples de trois ouvertures/clôtures ×3 cibles, 8 778 contrôles de bornes/quotient sur transitions natives, 12 SHA vérifiés. BTC/LTC/ETH USD, XRP absent de la source H1. TRAIN 1 458 heures août–septembre 2019, DEV 1 458 novembre–décembre 2019. Même cible H+1, aucun intrabar simulé, pas de retune.

| Bras | BTC | LTC | ETH |
|---|---:|---:|---:|
| LAST | 57,207 | 53,661 | 55,429 |
| COUNT | 55,858 | 53,661 | 54,812 |
| RANK | 53,356 | 54,487 | 54,812 |
| OPEN-RANK | 55,480 | 52,257 | 54,929 |
| FULL-LO | 55,862 | 52,643 | 55,040 |
| FULL-WIDTH | 54,838 | 52,775 | 54,972 |
| FULL-JOINT | 54,906 | 52,775 | 55,230 |
| BODY-LO | 54,947 | 54,264 | 54,842 |
| BODY-WIDTH | 53,227 | 52,241 | 54,867 |
| BODY-JOINT | 52,751 | 52,912 | 54,921 |
| BODY-LAG | 50,648 | 53,800 | 54,758 |
| GAP-JOINT | 54,461 | 51,991 | 53,455 |

BA en %.

- Sur 2 916 origines appariées TRAIN/DEV, 2 732 (93,69 %) intersections communes des trois plages complètes ; 1 652 (56,65 %) contiennent toutes zéro, moins saturées que les plages D1. Avec deux pairs, largeur maximale 2 sur BTC 1 388/1 458 heures DEV pour FULL, 855 pour BODY. Les codes BODY/FULL diffèrent sur 557 dates, BODY/retard sur 887.
- Cette désaturation n'est pas prédictive : BTC BODY-JOINT 52,751 % vs COUNT 55,858 %, −45 correctes nettes, borne −4,559 point ; LAST 57,207 %, +19 nettes vs COUNT, borne +0,458. FULL-JOINT 54,906 % sous COUNT. Aucune variante n'approche ou ne confirme 60 %.
- LTC BODY-LO 54,264 % contre COUNT 53,661 %, +9 nettes, borne −0,280 et versus BODY-LAG −1,243 ; ETH FULL-JOINT 55,230 % +6 nettes, borne −0,354. Pas de gain attribué.
- Le quotient GAP se transporte exactement au cas de deux pairs : LO=0, HI=2 si l'ouverture propre est positive, sinon nombre des pairs à ouverture strictement négative. Aucun effet de classement supplémentaire ; GAP-JOINT est inférieur aux repères sur trois cibles. Il n'y a pas d'inférence de simultanéité dans les intervalles.

CUT 55,308 % descriptif seulement ; cohortes différentes du repère gelé. Reproduction `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python evaluate.py <BTC2019> <LTC2019> <ETH2019>`. Agrégats uniquement. Réserve fermée.
