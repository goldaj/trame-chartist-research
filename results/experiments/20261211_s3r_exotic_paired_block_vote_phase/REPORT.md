# H1-1297 · Deux phases de lecture de la même fenêtre

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/paired_block_vote_phase_h1_1297.py). Deux replays identiques sur 43 800 origines. 190 fermetures (0,43 %), 156 en TRAIN long. Le filtre indépendant du bris d'égalité laisse 57 fermetures marché et 47 en TRAIN long (33 en court, pas de fit court).

- **55,717 % contre 55,714 % pour CUT**, +0,003 point ; IC95 % apparié [−0,088;+0,098] point. Brier 0,245643 contre 0,245642 ; pas de gain établi.
- Les décisions de direction coïncident exactement, au seuil de référence, avec la durée seule et avec une lecture d'écart sans polarité qui ne duplique pas la magnitude. Sur le premier signe opposé, somme des magnitudes et magnitude de la différence sont égales ; les deux colonnes n'apportent pas deux informations. Le filtre robuste décide exactement comme l'histogramme seul (55,720 %).
- Routage limité aux 190 fermetures : 55,714 % en brut, 8 décisions changées. Aucun candidat promu et réserve fermée.

[Métriques](metrics.json).
