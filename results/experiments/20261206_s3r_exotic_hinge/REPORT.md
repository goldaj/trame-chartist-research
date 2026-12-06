# Cycle H1-78 · HINGE : ouverture et corps à rendement net constant

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/7ebdb7f90a8d6a5ddcc840874ca070bbb32602b0/research/s3r_exotic/PROTOCOL_78_HINGE.md). Le token sépare la variation vers l’ouverture de celle du corps de chaque bougie minute. Les témoins redistribuent les mêmes sauts d’ouverture entre minutes, puis reconstruisent un corps compensatoire pour préserver le rendement et la trajectoire de toutes les clôtures.

| Variante | Direction H1, précision équilibrée |
|---|---:|
| Constante | 50,000 % |
| ORBIT-4 + heure | 55,011 % |
| PIVOT | 55,543 % |
| CUT | 55,714 % |
| HINGE frugal | 55,674 % |
| HINGE, décomposition réelle | 55,713 % |
| Sauts décalés | 55,677 % |
| Sauts permutés | 55,695 % |

HINGE et CUT sont pratiquement à égalité : −0,002 point (IC apparié 95 % −0,113 à +0,116). Les petits écarts face aux ouvertures synthétiques ne sont pas établis. Le Brier monte de 0,245642 à 0,245666. Le critère préspecifié échoue.

BTC/USD Bitstamp, 43 800 origines, cinq plis annuels 2017–21; toutes les grilles OHLC valides sur la cohorte d’évaluation, aucune réserve ouverte. Fixture d’ouverture alternative avec mêmes clôtures, reconstruction, échelle, échantillon futur, lacune et OHLC invalide; deux exécutions identiques octet pour octet. Python 3.12.16 / NumPy 2.3.5. [IC, Brier et provenance](metrics.json), données par cas hors Git.
`OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.hinge --out exotic78`

**Suite possible H1-79 :** encoder le volume uniquement pendant les épisodes de reprise après un choc de prix, et non dans la sélection de la frontière, avec un témoin qui redistribue les volumes dans la même heure sans bouger le prix, les frontières ni la distribution du volume.
