# J+1 — transport de la grammaire de cycle parité

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/83eeb65b083c00b20ef380edf070a278d18c1cfa). Même règle sans retouche qu'à H1. CSV Bitstamp 2012–21 strictement, FNV conforme. 16 384 fixtures, 5 256 différences PARITY/UNION sur mots courts, 546 fermetures du témoin retardé appariées, deux replays JSON identiques (7,678 s et 6,997 s).

| DEV | n | LAST | STATE | AGE | PARITY | UNION | RETURN | FIX4 | CLOCK-LAG | TOKEN-LAG | Borne PARITY−LAST pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44.059 | 46.920 | 44.857 | 51.554 | 51.800 | 49.509 | 44.956 | 48.227 | 54.595 | 4.420 |
| 2016 | 366 | 53.068 | 46.896 | 48.663 | 51.786 | 46.346 | 46.346 | 51.236 | 49.286 | 53.297 | -7.876 |
| 2017 | 365 | 46.597 | 46.597 | 46.387 | 49.855 | 50.237 | 50.237 | 52.388 | 46.382 | 49.180 | -1.575 |
| 2018 | 365 | 44.368 | 47.985 | 47.656 | 47.010 | 46.756 | 46.229 | 47.605 | 51.362 | 46.794 | -1.775 |
| 2019 | 365 | 51.005 | 51.005 | 50.074 | 49.890 | 55.626 | 56.526 | 54.681 | 49.809 | 53.133 | -8.644 |
| 2020–21 | 731 | 57.362 | 51.256 | 57.972 | 49.882 | 52.101 | 53.522 | 49.569 | 51.083 | 50.587 | -10.849 |

En 2015 PARITY bat LAST (+7,495 pp, borne +4,420) mais le témoin UNION est légèrement meilleur, TOKEN-LAG fait 54,595 %, et l'inversion simple de LAST donnerait 55,941 %. En 2016, malgré une borne positive contre UNION, PARITY perd devant LAST. En 2020–21, **PARITY 49,882 % contre LAST 57,362 %, 162 réparations et 211 nuisances** (−49 net, borne −10,849 pp). UNION et RETURN ne compensent pas ; AGE 57,972 % +7 net, borne −1,906 pp. Le code de PARITY diffère sur 532/731 origines de celui de UNION, de RETURN aussi ; cela ne compte pas les instants de fermeture eux-mêmes. Noeud de décision différent, pas avantage directionnel. La preuve synthétique de non-redondance n'est pas une preuve de prévisibilité. Retour à l'analyse des opportunités plutôt qu'ajuster le seuil de cette grammaire.

54 évaluations causales, aucune promotion, aucune réserve. Reproduction `node run.js <csv_2012_2021_LF>`. Aucun prix, poids, prévision par cas republié.
