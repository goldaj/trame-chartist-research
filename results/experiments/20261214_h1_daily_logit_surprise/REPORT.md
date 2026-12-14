# H1 · Seuil de surprise des prévisions quotidiennes

Sur les **8 760 heures** de 2021, la surprise des marges TWIN donne **53,432 %** contre **53,807 %** pour CUT : 137 réparations, 170 dégradations ; intervalle 24 h [−0,696 ; −0,037] point, exploratoire. Les **6 144** activations ne sont pas 6 144 changements de décision. Le seuil (0,017285 de marge) est ajusté sur une édition par jour, pas répétée à chaque heure. Les variantes variation signée sans seuil et surprise retardée choisissent zéro, préservant le repère. Le niveau signé reproduit 53,467 %.

Les éditions sont jointes par origine et délai d’une heure, pas par leur cible. Les cinq mutations du futur respectent les préfixes à seuil gelé ; ce test ne prouve pas une disponibilité historique en temps réel de TWIN. Aucun accès à la réserve ni promotion au registre canonique.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Métriques](metrics.json)
