# Collision du contraste d'ordre : la fin du chemin n'est pas recoverable par les inversions

Les 5 040 chemins ont 18 signatures globales (ordre brut + pondéré). Après suppression des zéros restent 180 chemins, toujours 18 signatures. Pour 8 des 18 signatures, le dernier mouvement non nul peut être de signe opposé : cela concerne **108 des 180 chemins denses (60 %)**. La longueur du suffixe signé final est ambiguë sur 90/180 (50 %). La collision n'est donc pas seulement due aux pauses. Seules 2 signatures déterminent un chemin dense unique.

Témoin exact : `[-1,1,1,2,-2,-1]` et `[1,2,-2,-1,-1,1]` ont la même signature `(-3,-4)`, mais l'une finit en baisse, l'autre en hausse. Revenir en arrière ou inverser tous les signes nie les deux éléments du code ; faire les deux à la fois donne exactement le même code. Les contrôles ont été vérifiés exhaustivement.

Conséquence : ne pas considérer la signature comme un résumé complet de l'ordre. Pour isoler le rôle de la fin de trajectoire, tester une ponctuation explicite de fin contre le suffixe brut à information égale, plutôt que multiplier les pondérations d'inversions. Les premiers tests [H+1](../20261212_h1_signed_order_inversion/REPORT.md) et [J+1](../20261212_d1_signed_order_inversion/REPORT.md) ne retiennent pas cette famille comme prédicteur. Ici, aucun marché ni décodeur ajusté. Reproduction : `python check.py`.
