# Translation conjointe des extrêmes monde · J+1

[Protocole avant résultats](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 SHA256 vérifiés, 330/695 TRAIN et 365/731 DEV sur chaque cible. 225 paires d'intervalles synthétiques, 96 différences D/MID, symétries vérifiées. Deux replays identiques SHA256 de la sortie JSON triée `ff8a771305d42af70a4f6695681e93d0a0343776bf7b9c27be6c5aa03f1b2eab`. 96 évaluations.

| Cible | DEV | LAST | COUNT | OWN-D | PEER-D | JOINT-D | MID | HIGH | LOW | BOTH | LAG-D | Borne D−COUNT (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 49,925 | 51,256 | 47,883 | 52,021 | 51,853 | 49,995 | 51,506 | 52,337 | -4,418 |
| BTC | 2020–21 | 57,362 | 59,011 | 57,901 | 54,279 | 55,165 | 56,424 | 58,260 | 58,082 | 54,748 | 54,601 | -7,878 |
| ETH | 2019 | 56,510 | 53,396 | 52,739 | 53,296 | 54,676 | 54,296 | 52,806 | 52,670 | 53,620 | 47,300 | -5,574 |
| ETH | 2020–21 | 55,271 | 55,506 | 54,359 | 53,475 | 54,774 | 53,683 | 53,834 | 56,293 | 53,614 | 56,376 | -4,942 |
| XRP | 2019 | 58,100 | 56,689 | 57,112 | 55,098 | 52,790 | 55,483 | 54,713 | 58,891 | 56,229 | 53,175 | -5,121 |
| XRP | 2020–21 | 56,684 | 57,029 | 56,869 | 54,985 | 55,439 | 55,659 | 55,549 | 55,228 | 54,679 | 52,425 | -3,936 |
| LTC | 2019 | 53,709 | 54,332 | 55,405 | 58,108 | 57,410 | 56,171 | 58,919 | 54,805 | 58,123 | 52,402 | -0,038 |
| LTC | 2020–21 | 53,245 | 51,533 | 51,124 | 52,911 | 51,932 | 51,315 | 50,927 | 50,223 | 52,911 | 52,373 | -1,370 |

**Quasi-alias structurel :** sans égalité d'extrêmes, chaque D vaut exactement (HIGH+LOW)/2, donc vote des trois pairs D = BOTH/2. Les différences sont observées sur 42/4 384 origines-cibles (9/731 BTC 2020/21), toutes dans le contexte d'égalités. Les capacités des deux têtes diffèrent (7 vs 13 classes par contexte) : même à code reparamétrable, le lissage par cardinalité peut changer des décisions ; les signatures ne suffisent pas à attribuer un effet à la structure. LTC 2020/21, PEER-D et PEER-BOTH donnent les mêmes décisions malgré trois codes différents. BTC récent les deux divergent sur 27 décisions (13 réparées/14 dégradées pour D). 

BTC 2020/21 PEER-D 54,279 % contre COUNT 59,011 %, 93 corrections/125 erreurs nouvelles ; borne −7,878 pp. OWN-D net +6 bonnes mais BA moindre (57,901 %). PEER-HIGH 58,260 % et LOW 58,082 % restent sous COUNT. Le meilleur témoin local LTC 2019 HIGH 58,919 % contre COUNT 54,332 %, borne +2,046 pp et +1,934 vs LAST ; aucun transport temporel (LTC 2020/21 50,927 %, 78R79H, borne −3,747 vs COUNT). Les bornes de PEER-D contre COUNT sont toutes négatives. Pas de preuve d'une amélioration du découpage de monde. Ne pas retuner ni promouvoir. Les têtes 2019 et 2020/21 sont apprises avant la fenêtre, pas de réserve 2022–26.

Rejouer `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <six dossiers archives épinglées BTC 2018/19, BTC 2020/21, ETH 2018/19, ETH 2020/21, XRP, LTC>`. Aucun prix ni prévision par cas republié.
