# GRAM · Les trois rangs rompent l’alias binaire
En ternaire, chaque marge a largeur au plus trois. Si les deux marges ont largeur un, leur ordre conjoint a largeur un aussi. Le dépassement conjoint se teste donc exactement par **antichaîne conjointe de quatre OU antichaîne conjointe de trois sans décroissance stricte marginale de trois**. La marge peut ensuite rattraper la largeur : mémoriser le premier arrêt, et non le dernier état. Pour une implémentation peu coûteuse, seuls les triplets/quadruplets terminant sur la nouvelle position doivent être ajoutés.

Avec corps `2102` et volume `1110`, une largeur de trois est déjà là à k=3 alors que l’excès n’arrive qu’à k=4 (marges 3,2 ; joint 4). Le volume `0111`, de même histogramme, ne ferme pas. Sur **59 049** mots synthétiques, les deux découpages diffèrent sur **16 323 (27,6 %)** ; 13 105 sont des fermetures à largeur trois sans excès constaté et 3 218 sont retardées jusqu’à la largeur quatre avec marge à trois. Aucun contre-exemple à l’équivalence opérationnelle, deux rejeux identiques. 
 
**Pilote proposé :** une variante ternaire avec témoin largeur trois, alignement volume à histogramme constant, mêmes durée et masque. Comparer les têtes sur les mêmes origines et pas de sélection sur la réserve. Aucun ajustement, aucune revendication prédictive.
 
`node research/trame_parallel/gram_ternary_chain_gap.js`
