# Cycle 73 · TERRACE : une bougie est-elle une zone plutôt qu’un point ?

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/1138544c0fd64c2a7b2e49bc61bcbbb0b62e0a03/research/s3r_exotic/PROTOCOL_73_TERRACE.md). Sur 24 et 72 heures antérieures, attribuer à chaque bougie close une masse fractionnelle correspondant à son intersection avec les bandes autour de la clôture actuelle. Les témoins conservent la largeur et le volume de chaque bougie, mais recentrent ou reflètent son intervalle.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | 55,71 % |
| CUT + densité des clôtures CAIRN | 55,68 % |
| TERRACE, intervalles observés | 55,66 % |
| TERRACE frugal, bande 24 h | 55,65 % |
| Mêmes intervalles recentrés | 55,73 % |
| Mêmes intervalles réfléchis | 55,74 % |

Les positions réelles des bornes ne font pas mieux que les intervalles recentrés sur **aucune des cinq années**, et n’améliorent pas CUT. Le dépassement ponctuel de CUT par les deux témoins ne valide pas l’hypothèse sur les mèches véritables. Contre les intervalles recentrés, delta −0,072 point (IC apparié 95 % −0,131 à −0,015). Brier 0,245462 pour TERRACE et 0,245450 avec recentrage, diagnostic descriptif. Le critère préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture de recouvrement et bougies plates, invariance d’échelle, futur, mauvais intervalle et lacune; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.terrace --out exotic73`

**Suite possible :** changer de famille. Décomposer la séquence des signes minute en motifs binaires à plusieurs fréquences (base de Walsh), puis comparer 4, 16 et 63 composantes non constantes à des permutations et à un résumé de signes sans syntaxe. Tester si l’ordre des alternances apporte quelque chose au-delà de leur total.
