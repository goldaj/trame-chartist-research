# WORLD · Les bougies BTC et PAXG ne donnent pas les vrais extrêmes du ratio

À des barrières de ±0,3 % en log, au moins une des deux touches reste indéterminée dans **7 004/11 646** fenêtres (60,1 %). Pour **8 052**, les deux touches sont compatibles **séparément** avec l’enveloppe extérieure, mais **1 736** seulement sont imposées toutes les deux par les bornes intérieures du modèle. En élargissant la bande à ±0,6 % puis ±1,2 %, l’indétermination passe à 5 520 puis 2 286 fenêtres. Diviser le plus haut du BTC par le plus bas du PAXG comme s’ils étaient synchrones ne fournit donc pas une mèche croisée observée. Ces bornes supposent deux trajets dans les plages archivées, pas des prix exécutables ni des ordres de passage vérifiés.

Rejouer : `PYTHONPATH=. python research/trame_parallel/world_gold_barrier_bounds.py`. Deux sorties identiques, SHA épinglés, pas de fit ni direction.
