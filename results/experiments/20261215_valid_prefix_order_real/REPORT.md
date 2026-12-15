# BTC : le certificat d’ordre est plus fréquent, pas infaillible hors simulation

Borne p95 ajustée uniquement sur les périodes TRAIN, chemins open–close sans gaps. Derniers deux pas encore non observés dans chaque horizon.

| Lot | Ordres certifiés | Erreurs | Deux dates certifiées |
|---|---:|---:|---:|
| H+1 2020 | 1 543/8 784 | 11 | 86 |
| H+1 2021 | 2 893/8 760 | 24 | 157 |
| J+1 2020 | 75/366 | 0 | 4 |
| J+1 2021 | 136/365 | 0 | 14 |

Aucune erreur lorsque le suffixe respecte effectivement sa borne. Sur J+1, 8 puis 14 ordres certifiés ont pourtant subi un dépassement : zéro erreur observée n’est pas une garantie. À H+1, le p99,9 réduit la couverture à 35 puis 50 ordres, sans erreur observée ; le maximum historique n'en certifie que deux puis zéro. Les hypothèses concernent une courbe synthétisée à partir des bougies, pas le prochain mouvement ; aucun score prédictif ni accès à la réserve.
