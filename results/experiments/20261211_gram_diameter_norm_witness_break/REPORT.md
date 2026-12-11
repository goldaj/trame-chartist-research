# GRAM · Quand le diamètre de deux géométries cesse de désigner les mêmes points

Chaque lettre ajoute une diagonale du plan : signe en x et force relative en y. Comparer **les ensembles complets** des paires d'indices au diamètre euclidien (carré entier) et au diamètre de Manhattan. Fermer au premier préfixe 4–8 où deux ensembles auparavant en accord (intersection non vide) deviennent disjoints. Un compromis sur un seul bris d'égalité n'est pas cette règle. Contrôle : remplacer Manhattan par le maximum des coordonnées sans toucher à la marche.

- Sur 65 536 mots, règle principale : **96 fermetures (0,15 %)**, exclusivement à huit lettres. Le témoin max : 1 064 fermetures à 6/7/8 (256/416/392). Les deux axes sont bornés et mesurés sans flottants.
- 00001211 : à sept lettres la corde (0,5) est commune à la lecture euclidienne et à Manhattan ; à huit, l'euclidienne prend (0,8), Manhattan conserve (0,4)/(0,5). Le même histogramme permuté en 00001121 ne ferme pas. Une ancienne corde qui était maximale des deux côtés ne peut disparaître des deux ensembles sans apparition de nouvelles extrémités ; observer séparément si un diamètre a progressé seul ou les deux.
- Test de répétition : mêmes sorties sur deux replays. Aucun prix lu, aucun score BTC.

Avant transfert : vérifier le seuil de 40 occurrences par règle ; aucune promesse de support pour le diamètre de Manhattan. Contrôles sur même masque : durée, norme et diamètre seuls, ordre inversé, corde départ-arrivée à la place du diamètre, en gardant la règle principale préspécifiée. Le témoin max ne peut pas remplacer après coup la branche principale. [Code](../../../research/trame_parallel/gram_diameter_norm_witness_break.py) · [Métriques](metrics.json).
