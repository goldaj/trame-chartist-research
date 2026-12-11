# H1-1299 · Apprendre quand changer la coupe suivante

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/learned_causal_cut_policy_h1_1299.py). Deux replays identiques sur 43 800 origines. Choix de la règle avant lecture de chaque nouveau token ; chacune des seize politiques est simulée chronologiquement avec ses propres préfixes.

- Les trois blocs de validation interne 2014/2015/2016 choisissent la politique **14** (50,560 % en moyenne sur le décodeur brut interne). La sélection placebo avec labels décalés choisit 3 ; le meilleur candidat fixe en TRAIN est la revisite, 15. Aucun de ces choix ne consulte MONITOR.
- Au lot exploratoire : **55,633 % contre 55,714 % CUT**, −0,081 point ; IC95 % apparié [−0,196;+0,035] point. Brier 0,245638 contre 0,245642 ; 763 décisions changées (1,74 %).
- La sélection apprise fait mieux que l'ancienne règle manuelle 55,598 %, le placebo de sélection 55,595 % et le fixe choisi 55,555 %. Mais l'échappée fixe non retenue sur TRAIN donne 55,685 % et la durée seule au même découpage 55,661 %. Pas de promotion ni sélection a posteriori.

[Métriques](metrics.json). Réserve fermée.
