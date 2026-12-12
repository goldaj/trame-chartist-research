# H+1 : la découpe ordinale disjointe perd face à CUT

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **43 837 origines TRAIN**, **43 800 origines MONITOR** et 43 792 actives dans les quatre bras. Le contenu des mots est identique (âge, durée, forme de la courbe), qu’ils se ferment par l’ordre des points ou selon une horloge. Les huit heures non admissibles restent à CUT, aucune abstention.

| Découpage | Précision sur MONITOR complet | Corrections / nouvelles erreurs | Brier ↓ |
|---|---:|---:|---:|
| CUT | 55,714 % | — | 0,245642 |
| Triplets opposés disjoints | 55,380 % | 1 123 / 1 247 | 0,245680 |
| Triplets recouvrants | 55,355 % | 1 075 / 1 213 | 0,245765 |
| Témoin par âge | 55,711 % | 289 / 290 | 0,245615 |
| Bloc de huit valeurs | 55,699 % | 258 / 264 | 0,245668 |

Les triplets disjoints perdent **0,334 point** contre CUT (IC 95 % mensuel **−0,570 à −0,101**). Ils ne battent pas non plus les deux témoins d’horloge en score brut. Ce test n'écarte pas tous les modes de lecture des ordres, mais invalide l’hypothèse pratique de promotion de cette frontière à contenu fixé. Aucun candidat horaire retenu, pas de réoptimisation sur le même lot.

Réutiliser les scripts [lecture ordinale](../20261212_h1_disjoint_order_preflight/check.py), [témoin par âge](../20261212_valid_ordinal_duration_and_erasure/check.py) et [métriques](../20261212_h1_classic_indicator_panel/check.py) comme `ord_input.py`, `ord_valid.py`, `tech_input.py` près du script. Exécuter depuis le cache `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Préfixes et cibles exacts, pas de réserve ni de cas publiés.