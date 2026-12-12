# H+1 : 5 131 fermetures avec deux triplets disjoints

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **43 824 clôtures BTC/USD Bitstamp** 2017–21 ; la grammaire n’a pas accès à la direction suivante. Les deux tendances strictes exigent trois points chacune et ne peuvent pas partager un indice.

| Découpage | Fermetures | Expirations | Durée moyenne, expirations incluses |
|---|---:|---:|---:|
| Triplets disjoints | 5 131 | 667 | 7,56 h |
| Recouvrement autorisé | 5 467 | 708 | 7,10 h |
| Blocs de huit heures | 5 478 | sans objet | 8 h |

Seules **11,50 %** des limites du bras disjoint sont des expirations. Il ne se réduit donc pas au chronomètre maximal. Avec le témoin recouvrant, Jaccard exact des fermetures **32,03 %** ; **74,82 %** des fermetures disjointes ont une fermeture recouvrante à une heure près. Le témoin fixe en retrouve **37,54 %** à une heure près. Les 999 à 1 042 fermetures disjointes par année suggèrent une couverture stable, pas un gain prédictif.

Suite : comparer à un témoin qui imite la durée sur TRAIN et à découpage recouvrant à entrées égales, et conserver les cas expirés comme état distinct. Vérification préfixe et échelle réussie, calcul 0,66 s. `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py` depuis le cache. Pas de score, de prix publié ni de réserve.