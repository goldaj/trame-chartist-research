# BTC : le témoin ordinal imite la durée sans retrouver les mêmes coupures

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **43 824 heures Bitstamp** 2017–21 ; taux par âge estimés avant 2017, toutes les limites réelles conservées. Pas de cibles ni de score.

| Découpage | Clôtures | Expirations | Durée moyenne |
|---|---:|---:|---:|
| Triplets opposés disjoints | 5 131 | 667 | 7,56 h |
| Deux triplets survivant à un effacement | 2 954 | 1 834 | 9,15 h |
| Témoin par âge | 4 389 | 1 172 | 7,88 h |

Le témoin par âge passe les limites déclarées : durée **+4,25 %**, distance de variation totale **0,0977**. Il expire cependant plus souvent ; tester la fréquence d’expiration explicitement au lieu de déclarer les bras identiques. La règle par effacement ferme hors expiration dans **61,70 %** des limites, donc ne dégénère pas en simple minuteur, mais n’a que **5,51 %** de Jaccard exact avec les fermetures disjointes (27,27 % retrouvées à ±1 h). Durées trop différentes pour les traiter comme deux variantes strictement appariées.

Copier le [lecteur](../20261212_h1_disjoint_order_preflight/check.py) près du script sous `ord_input.py`. Depuis le cache, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Contrôles de préfixe et d’exposition réussis. Aucun prix, direction ou poids publiés ; aucune réserve ouverte.