# GRAM — Une coupe par variation distingue des boucles invisibles à la coupe temporelle
Énumération de **4 096 chemins**. La signature de trois parts de mouvement reste identique après subdivision colinéaire, que l'on subdivise chaque pas ou un pas sur deux ; celle par temps physique aussi. Dans cette fixture particulière, le comptage naïf des pas est également identique après ces deux raffinements, car les nouvelles subdivisions sont équilibrées entre les trois coupes. Cela n'en fait pas une propriété générale.

Ajouter une petite boucle au troisième pas, avec mêmes durée et déplacement final, modifie le token par mouvement dans **1 472 cas (35,94 %)** et le token par comptage naïf dans 2 800 cas ; le token par temps physique ne change pas. Répartir la même boucle sur tous les pas modifie encore le token par mouvement dans **1 444 cas (35,25 %)** alors que le comptage naïf n'en change aucun. À durée, déplacement final et même signature temporelle fixés, **119 des 135 groupes** contiennent plusieurs signatures par mouvement : c'est une information distinctive, pas la preuve qu'elle annonce le prochain token.

Pour un test réel, fixer la fréquence et distinguer un changement d'échantillonnage d'une vraie excursion. Ne pas interpoler un passage manquant sur le marché : la monotonie de la subdivision est connue seulement dans cette fixture. Aucun résultat de marché ni réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Résultats complets](results.json).
