# GRAM · Réparer une excursion demande plus que solder sa somme

Sur chaque préfixe de 5–8 lettres ±1/±2, un lecteur peut supprimer un intervalle contigu intérieur (jamais les deux bords ni moins de trois éléments conservés). Calcule deux coûts en nombre de lettres : effacement minimal pour obtenir une somme nulle ; effacement minimal pour une somme nulle **et tous les cumuls non négatifs**. Fermer au premier mot où le second coûte davantage et a une réparation minimale unique. Les coûts portent sur le seul mot déjà vu ; on n’efface aucune bougie réelle et on ne change pas la cible. Mesurer durée, écart de coûts et position de la coupe.

Fixture : +1,−2,+2,+1,−2 est déjà de somme nulle mais franchit −1. Enlever l’intervalle intérieur (−2,+2) donne +1,+1,−2 et tous les cumuls admissibles. Coûts 0 et 2, unique. Un suffixe futur ne change pas l’arrêt.

Décompte JS indépendant : **3 830** premiers arrêts sur 65 536, contre **3 987** en permettant plusieurs réparations et **2 887** quand le coût de la somme doit aussi être non nul (aucun raccourci par un mot déjà neutre). Pilote : durée et histogramme, côté miroir non positif, simple coût de neutralité et ablation de l’unicité. [Fixture Python](../../../research/trame_parallel/gram_internal_bridge_repair.py). Sans données BTC, ajustement ni changement de compteur.
