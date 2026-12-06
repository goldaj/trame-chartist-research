# Cycle 64 · WAKE : qui bouge en premier, prix ou volume ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/9ca2a66dd55ceaf4954f4ed975a578ad2448978f/research/s3r_exotic/PROTOCOL_64_WAKE.md). Un champ d’aire signée compare l’ordre des retours et des volumes centrés à la minute. Sur une fixture, il sépare +0,25 de −0,25 avec la même trajectoire de prix, les mêmes paires minute non ordonnées et un couplage instantané nul.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,0000 % |
| ORBIT-4 + heure | 55,0115 % |
| PIVOT | 55,5427 % |
| CUT | 55,7143 % |
| CUT + WAKE | 55,7143 % |
| Témoin paires mélangées | 55,7143 % |
| Témoin couplage instantané | 55,7165 % |
| Témoin décalage d'une minute | 55,7121 % |

Même score agrégé que CUT, mais pas forcément mêmes décisions. L'intervalle apparié sur le delta va de −0,0089 à +0,0089 point. WAKE gagne une année sur cinq contre chaque comparatif, avec un Brier de 0,24564207 contre 0,24564200 pour CUT. Le test préspecifié échoue. La pénalisation Ridge est inchangée et agit sur des champs d’amplitudes différentes : aucun avantage de cette représentation **à cette échelle**, pas de conclusion universelle sur le lien prix–volume.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21, grille complète sur la période évaluée, aucune réserve ouverte. Fixture, réversion, invariance indépendante des unités, modification future et lacune, plus deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.wake --out exotic64`

**Suite possible :** réintégrer ce qu'ARROW écartait : les séquences de minutes sans changement de clôture. Tester si la durée de ces pauses modifie la direction du mouvement suivant parmi les événements déjà clos, avec mêmes signes et mêmes pauses mais associations permutées comme témoin.
