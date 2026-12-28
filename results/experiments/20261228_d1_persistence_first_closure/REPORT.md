# Première clôture topologique : couper au relief persistant · J+1

[Protocole avant fit](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Gel](https://github.com/goldaj/trame-chartist-research/commit/cdf5d5d8a37ed2acebe13539e57e7bcea8252950)

15 689 chemins synthétiques et 286 050 vérifications de préfixes recalculés indépendamment ; 2 365 cas où l'horloge de proéminence diffère de l'horloge simple (comparaison états complets). L'échelle affine croissante et la réflexion conservent les frontières et permutent les champs comme attendu. Le minimum 4 et maximum 8 intervalles sont respectés. Aucun état rétroactivement réémis. L'amorce 2012 est fixée ; pas d'invariance revendiquée à l'amorce. 48 évaluations sur mêmes dates pour les 8 bras.

| DEV | LAST | AGE | LENGTH | DYN | SIMPLE | FIX4 | ROLL8 | LAG | Fermetures DYN/forcées |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 46,401 | 43,758 | 47,498 | 48,975 | 45,839 | 48,314 | 46,950 | 53/27 |
| 2016 | 53,068 | 49,560 | 51,264 | 50,238 | 49,460 | 49,130 | 49,295 | 49,487 | 55/24 |
| 2017 | 46,597 | 50,900 | 49,301 | 49,623 | 51,560 | 49,777 | 51,945 | 50,990 | 51/33 |
| 2018 | 55,632 | 51,009 | 49,827 | 52,359 | 47,405 | 42,909 | 52,290 | 49,751 | 56/27 |
| 2019 | 51,005 | 45,124 | 53,829 | 52,765 | 54,843 | 49,343 | 59,681 | 48,509 | 54/24 |
| 2020–21 | 57,362 | 50,191 | 52,931 | 53,094 | 52,857 | 52,192 | 49,701 | 52,604 | 111/46 |

BA en %. 2019 ROLL8 reproduit le 59,681 % du précédent STRONG, malgré un TRAIN réduit d'une origine par l'amorce commune. DYN 52,765 % et SIMPLE54,843 %, tous sous ROLL8 ; les bornes ne valident pas la coupure dynamique. En 2020/21 DYN53,094 vs ROLL8 49,701 et LAST57,362 %, borne −7,437 pp contre LAST ; SIMPLE52,857, FIX4 52,192 et LAG52,604. 111 fermetures dont 46 forcées, 477/731 codes DYN différents de SIMPLE. La frontière est réellement différente, mais l'information ne se convertit pas en décisions utiles. Ne pas raccourcir artificiellement le support aux seules fermetures ; ici toutes origines. Aucun 60 % confirmé, réserve fermée, pas de retune.
