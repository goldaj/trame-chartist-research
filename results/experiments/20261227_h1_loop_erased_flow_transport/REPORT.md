# Transfert horaire de l'effacement des boucles d'états

Protocole préalable [7574714](https://github.com/goldaj/trame-chartist-research/commit/75747147ab21bf87892538804bbfbe8a0274f2d3). 16 archives natives Bitstamp vérifiées, 8751 TRAIN 2018 / 2910 TEST 2019, mêmes 8 variations contiguës, rejet du trou entre septembre et novembre. Fixture exhaustive 65536 chemins, conservation cycles+résidu et inversion score total, deux exécutions identiques : PASS.

| Bras | BA % | Changements vs LAST | Borne basse Δ LAST pp |
|---|---:|---:|---:|
| LAST | 56.004 | 0 | 0.000 |
| MAG | 56.004 | 0 | 0.000 |
| TOTAL | 56.004 | 0 | 0.000 |
| CYCLE | 56.004 | 0 | 0.000 |
| RESIDUAL | 56.004 | 0 | 0.000 |
| CYCLE-COUNT | 56.004 | 0 | 0.000 |
| CYCLE-PERM | 56.004 | 0 | 0.000 |

Sur 2910 heures, 53 n'ont aucun cycle non trivial, 1035 en ont un, 1822 au moins deux ; 1412 scores de cycle non nuls. Malgré ce support abondant **les sept bras reproduisent exactement les mêmes 2910 décisions de LAST (56,004 %)**. Le flux asymétrique sur cycles, le résidu et leur permutation ne changent aucune direction. Pas une preuve universelle d'inutilité, mais aucune raison de compter ces scores égaux comme des gains indépendants. À J+1 la même grammaire change de nombreuses décisions et dégrade le résultat. Information de représentation différente, orientation H+1 robuste sur ces dates. CUT non apparié, réserve fermée, aucune promotion. Reproduction `python runner.py <2018 Q1/Q2> <2018 Q3> <2018 Q4> <2019 quatre mois>` ; prix, poids et décisions individuelles non publiés.
