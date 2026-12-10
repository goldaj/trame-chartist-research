# GRAM · Quatre phrases incompatibles avec un arbre
Chaque distance de rang L1 compte les seuils ordinaux qui séparent deux rangs. Un seuil 1+3 ajoute 1 aux trois sommes d'appariement ; un seuil 2+2 ajoute 0 à sa séparation et 2 aux autres. Donc chaque somme vaut une constante commune moins deux fois la masse de sa séparation. Le maximum unique équivaut exactement au minimum unique parmi les trois masses. Si exactement deux types sont présents, le type absent est le minimum unique : violation garantie. Si tous les trois sont présents, il faut vérifier le minimum, pas simplement détecter la diversité.

La fixture `00|01|10|11` donne les sommes (2,2,4) et coupe ; `00|01|01|11` donne (2,2,2), sans coupe malgré les mêmes histogrammes par phrase. **597 233 mots synthétiques** : 24/256 violations (q=2, k=2) ; 20832/65536 violations (q=2, k=4) ; 187848/531441 violations (q=3, k=3). Zéro divergence entre méthodes, deux rejeux identiques.

**Pilote H+1/J+1 proposé, non lancé :** former quatre groupes contigus de k=2,3,4 dans chaque préfixe 4k, arrêter et mémoriser dès la première violation sans remanier l’historique. La preuve d’extension en colonnes ne porte pas sur le repartitionnement contigu ; la causalité du pilote vient du calcul arrêté au premier préfixe observé. Comparer masses seules, durée, même masque et déphasage à histogrammes intra-phrase fixes. Même cible que CUT/TWIN, pas de test sur la réserve. Aucune revendication d’invention de la condition des quatre points ni de gain BTC.

`node research/trame_parallel/gram_quartet_metric.js`
