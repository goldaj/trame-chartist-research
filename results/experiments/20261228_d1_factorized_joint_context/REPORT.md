# Transfert du contexte conjoint factorisé J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/2811a46b7ae04d3476ad7f41e3dc550cd6ecd939/results/experiments/20261228_d1_factorized_joint_context/PROTOCOL.md). 42 évaluations, 150 912 contrôles de normalisation et ordre de produit (toutes 6 fenêtres), fixture duplication logodds 2,7357/1,3857 exactement comme H1. Mêmes règles et paramètres, aucun retuning. 4096 états potentiels du lookup.

| DEV | LAST | NB-SIGN | NB-CANDLE | NB-ALL | CHAIN-ALL | TREE-ALL | LOOKUP |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 51,204 | 45,769 | 50,140 | 46,218 | 49,824 | 44,690 |
| 2016 | 46,932 | 53,004 | 44,881 | 51,337 | 52,234 | 50,055 | 51,767 |
| 2017 | 46,597 | 54,325 | 46,538 | 52,405 | 53,419 | 54,524 | 49,348 |
| 2018 | 44,368 | 47,573 | 48,749 | 48,865 | 48,090 | 51,047 | 50,852 |
| 2019 | 51,005 | 51,022 | 48,547 | 50,822 | 52,651 | 50,440 | 55,127 |
| 2020–21 | 57,362 | 50,685 | 51,399 | 51,561 | 48,451 | 49,906 | 49,643 |

BA en %. 2020/21 : NB-CANDLE 51,399 contre LAST57,362 %, borne−9,786 pp, 143 réparations et185 dégradations (−42 nettes). NB-ALL 51,561, TREE49,906. NB-CANDLE améliore légèrement NLL 0,690323 vs0,691466 mais pas la décision. Les bras du modèle factorisé ne transportent pas le gain local observé sur H1 nov.–déc. 2019. en 2017 il atteint 54,524 % vs LAST46,597 (borne+2,281 pp), puis 2019 à50,440 et 2020–21 à49,906. La faiblesse du témoin historique et l'instabilité par époque limitent l'interprétation. En 2018 amortissement de l'orientation LAST avec amorce t33, 44,368 au lieu du témoin t10 55,632.

| TRAIN avant | N | États LOOKUP vus | Max BA TRAIN % | Cas DEV absents TRAIN |
|---|---:|---:|---:|---:|
| 2015 | 1062 | 799 | 88,988 | 218 |
| 2016 | 1427 | 998 | 86,470 | 171 |
| 2017 | 1793 | 1152 | 84,860 | 122 |
| 2018 | 2158 | 1267 | 83,075 | 123 |
| 2019 | 2523 | 1383 | 81,464 | 117 |
| 2020 | 2888 | 1488 | 80,829 | 199 |

**LOOKUP TRAIN80,829 %** sur2 888 observations et 1 488 états vus avant 2020, contre seulement49,643 % en DEV ; 199/731 cas DEV avec clé absente. La factorisation n'est pas un substitut à l'information qui manque. Elle limite la mémorisation mais rien ne démontre une amélioration transportable des choix de signe.

Reproduction : `node run.js <CSV borné lignes 1–3654>`, V8 monothread 4,1 s. Bitstamp D1 2012–21, FNV1a64 8bc16902c74ab2e0, Git SHA a8f2da91cb00fce75117ba5bf000384f240abd56, agrégats seulement. Aucun poids/arbre appris publié. Borne descriptive sur fenêtres réutilisées, TWIN gelé non apparié, réserve fermée, aucun 60 % confirmé.
