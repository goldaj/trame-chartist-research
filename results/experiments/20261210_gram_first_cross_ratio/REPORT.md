# GRAM · PREMIER-PASSAGE-CROISÉ

Sur **4 096** séquences de six bougies appariées, **2 948** contiennent une transition « direction du premier passage déterminée → les deux directions deviennent possibles » dans le modèle à quatre ordres. Pour **1 225** de ces coupes, imposer haut puis bas sur les deux actifs produit à la place une bougie où aucun seuil n’est franchi. Le témoin construit donne exactement ce cas : on ne peut pas inférer l’ordre d’une éventuelle touche à partir des deux jeux d’extrêmes. La frontière est une propriété des chemins possibles, pas un événement nécessairement réalisé.

Rejouer : `node research/trame_parallel/gram_first_cross_ratio.js`. Deux sorties identiques. Les rangs des extrêmes sont synchronisés par construction, pas dans les données réelles : mesurer d’abord l’alias ou obtenir des observations intrabougie qualifiées. Aucun score BTC.
