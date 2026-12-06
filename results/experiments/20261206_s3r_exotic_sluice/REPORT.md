# Cycle 62 · SLUICE : ordre des premiers franchissements

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/c63b10f1bc3192499e5411101845b3d133622d11/research/s3r_exotic/PROTOCOL_62_SLUICE.md). On compare les premiers franchissements dans l'heure courante de trois niveaux issus de la précédente : première clôture minute, médiane, clôture finale. Le token note l'ordre des six types (haut/bas × trois niveaux). Le témoin canonique conserve les mêmes niveaux, comptes et présences, mais impose un ordre fixe.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,00 % |
| ORBIT-4 + heure | 55,01 % |
| PIVOT | 55,54 % |
| CUT | **55,71 %** |
| CUT + comptages/positions, sans ordre | 55,66 % |
| CUT + ordre canonique | 55,67 % |
| CUT + SLUICE, ordre observé | 55,59 % |

L'ordre réel est à **−0,120 point** de CUT (IC 95 % apparié **−0,205 à −0,037**) et perd dans les cinq années. L’écart à l'ordre canonique est −0,072 point (IC −0,149 à +0,009) : il n'y a pas d'avantage attribuable à l'ordre des premières traversées. Le Brier SLUICE est de 0,245669. Ce résultat ne teste ni les temps exacts après les franchissements, ni toutes les syntaxes possibles.

BTC/USD Bitstamp, cinq plis annuels 2017–21, 43 800 origines, deux heures M1 raccordées partout sur ces plis. Aucune réserve ni validation indépendante. Tests de séparation sur fixture à compte identique, invariance de l'échelle et des minutes futures, neutralité d'une lacune, plus deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [Métriques et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.sluice --out exotic62`

**Suite :** quitter les niveaux fixes et tester l'irréversibilité locale : fréquences de motifs ordinaux de trois clôtures, soustraites de celles de leurs motifs en temps inverse. Témoins : fréquence non orientée et permutation de l'ordre des points. Comparer échelles et budgets à information égale, avec CUT gelé.
