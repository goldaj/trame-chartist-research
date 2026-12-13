# BTC 2021 : la coupe corps/mèches robuste n'a pas assez d'occasions

Sur 8 760 cibles H+1 (8 758 fenêtres M1 complètes), CUT local = **53,807 %**. On a compté les erreurs accessibles à la coupe sur les cinq bougies closes prévues, sans ajuster de modèle.

| Règle | Coupes | Erreurs CUT accessibles, baisse/hausse | Plafond avec correction parfaite | Plafond du témoin à histogramme identique |
|---|---:|---:|---:|---:|
| Corps avant mèches, arbitraire | 5 092 | 1 190 / 1 155 | 80,587 % | 80,453 % |
| Toute permutation dans chaque paquet | 1 125 | 270 / 242 | **59,657 %** | 59,750 % |
| En plus, une inversion voisine autorisée | 36 | 8 / 9 | **54,001 %** | 53,966 % |

La deuxième règle, même avec connaissance parfaite de la cible sur chaque occasion, ne permet pas de franchir 60 % sur ce lot. L'ordre réel ne donne pas une meilleure couverture d'erreurs que la moyenne exacte du témoin (512 contre 520,42). La troisième réduit encore le support de 96,8 % ; c'est un stress test, pas une estimation du décalage d'une vraie horloge. Les deux champs sont calculés sur la même bougie ; ce n'est pas une nouvelle source d'information par rapport à OHLC. Si les deux caractéristiques n'ont pas d'ordre réel dans la bougie, ne pas promouvoir le premier bras, dont la couverture est due à un ordre imposé. Ne pas assouplir les conditions après observation pour contourner ce résultat.

Deux rejeux identiques. [Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json). `python run.py <Bitstamp BTCUSD 2021 M1.csv.gz> <CUT.npz>`. Aucun score d'un modèle candidat et réserve fermée.
