# Cycle 77 · LANTERN : obstacles et visibilité sur la courbe

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/3ae57d05609b7d5297e9328fd252895a48198ddb/research/s3r_exotic/PROTOCOL_77_LANTERN.md). Deux points minute sont reliés si tous les points intermédiaires sont sous leurs deux niveaux. Le graphe symétrique capte les obstacles en sens inverse. La version riche encode les arêtes, leurs longueurs et leur position sur 15, 30 et 60 minutes.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,000 % |
| ORBIT-4 + heure | 55,011 % |
| PIVOT | 55,543 % |
| CUT | **55,714 %** |
| LANTERN frugal, 2 champs | 55,711 % |
| LANTERN riche, 24 champs | 55,659 % |
| Témoin à blocs réordonnés | 55,671 % |
| Témoin à points permutés | 55,696 % |

La version riche ne bat CUT que deux années sur cinq. Elle ne fait pas mieux que les clôtures réordonnées. La version frugale retrouve presque exactement le score de CUT, mais sans gain établi. Les obstacles peuvent être encodés et vérifiés sans pour autant renseigner sur le sens de l’heure suivante. Le critère préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; aucune réserve ouverte. Fixture vallée/pic, égalité bloquante et pente monotone, neutralité d’une lacune, invariance monotone et future; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.lantern --out exotic77`

**Suite possible :** séparer dans chaque variation minute le saut entre la clôture précédente et l’ouverture, puis le mouvement entre ouverture et clôture. Tester si ce découpage apporte une information que le rendement clôture-à-clôture ne contient pas, contre des découpages synthétiques à sommes identiques. Utiliser uniquement les bougies entièrement connues.
