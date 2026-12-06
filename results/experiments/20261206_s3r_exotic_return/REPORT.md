# Cycle 72 · RETURN : les retours après excursion

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/f41389b10d8673257b863d627b123c8ac1ae5398/research/s3r_exotic/PROTOCOL_72_RETURN.md). En plus de combien de clôtures passées sont proches de la clôture actuelle, le token encode combien de fois elles sont revenues dans la bande, de quel côté et à quel moment. Les deux témoins conservent les mêmes extrémités, visites et densité, mais modifient l’ordre historique des visites.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,000 % |
| ORBIT-4 + heure | 55,011 % |
| PIVOT | 55,543 % |
| CUT | 55,714 % |
| CUT + densité CAIRN | 55,680 % |
| RETURN, quatre bandes | 55,724 % |
| RETURN frugal | 55,725 % |
| Intérieur en ordre inverse | **55,751 %** |
| Intérieur permuté | 55,717 % |

Le gain de RETURN est de +0,010 point face à CUT (IC apparié 95 % −0,170 à +0,192) et +0,045 face à la densité seule (IC −0,014 à +0,101). Le témoin à trajectoire retournée obtient le meilleur score ponctuel : on n’attribue donc pas l’écart à la chronologie réelle des retours. Le Brier est de 0,245471 contre 0,245478 pour la densité seule, et 0,245455 pour le témoin permuté. Le critère préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture mêmes visites à ordre différent, côté de provenance, pas de visite, échelle, échantillon futur et lacune; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.returning --out exotic72`

**Suite possible :** changer la donnée géométrique : comparer la densité des clôtures à un profil de l’intervalle bas–haut des bougies déjà closes. Attribuer une masse fractionnelle aux bandes autour du prix courant en divisant par l’étendue de chaque bougie, puis comparer à des intervalles synthétiques de même largeur centrés sur la clôture et aux clôtures seules. Le test doit isoler ce qu’apporte la position réelle des mèches.
