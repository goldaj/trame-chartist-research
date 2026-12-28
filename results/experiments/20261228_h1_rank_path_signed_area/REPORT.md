# Transport H1 de l'aire rang-prix/volume

[Protocole avant fit](PROTOCOL.md). Seize fichiers Bitstamp natifs 2018/19 épinglés, prix à précision native (entier 10⁻⁸ USD) et volumes décimaux non arrondis. 59 049 fixtures synthétiques Python concordantes avec JS, 47 510 aires non nulles, neuf couples association/signe et invariances. Deux sorties strictement identiques SHA-256 `41d002323438a85e57d33d52fbf6283766158901a41845940e6a28ec5aab9e28`. TRAIN 8 754 heures 2018, deux fenêtres communes de 1 458 heures, aucun pont de données à travers un trou. Aucun prix ou résultat par origine publié.

| Fenêtre | LAST | COUNT-LAST | ASSOC | AREA | ABS-AREA | ASSOC-AREA | AREA-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,853 | 54,853 | 54,853 | 54,853 | 54,853 | 55,124 | 54,853 |
| 2019NovDec | 57,207 | 57,207 | 57,207 | 57,207 | 57,207 | 56,998 | 57,207 |

COUNT, association, aire orientée et taille seule ainsi que retard identiques à LAST aux deux fenêtres (0 bascule). Le bras conjoint est le seul à modifier quelques décisions : août–sept 7 réparations/3 dégradations, delta +0,270 pp, borne −0,078 pp ; novembre–déc 6 réparations/9 dégradations, delta −0,209 pp, borne −0,684. Le signal historique J1 ne se transporte donc pas en horaire sous ce décodeur. L'aire peut être différente pour deux parcours de même association sans pour autant changer la classe prédite. Ne pas retoucher les seuils ; aucune promotion. CUT non apparié, réserve fermée, objectif 60 % non confirmé.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py BTC_2018_H1 BTC_2018_T3 BTC_2018_T4 BTC_2019`. [Métriques](metrics.json).
