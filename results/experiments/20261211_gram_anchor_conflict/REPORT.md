# GRAM — Conflit des ancres de facteurs

Deux relectures identiques. 282/1 024 fenêtres ferment (27,54 %) : 64 à longueur 7, 112 à 8, 64 à 9 et 42 à 10. Aucun changement après troncature du futur. Une ancre optimale contient le moins de positions possible pour toucher au moins une occurrence de chaque facteur distinct.

`0000001110` et `0000010011` ont même longueur, trois symboles 1 et deux ancres requises au minimum pour chaque ordre. Le premier admet un jeu de positions optimal pour les deux ordres ; le second n’en admet aucun. Ce n’est donc ni une règle de longueur, ni un compteur de symboles ou de taille de l’ancre. Pour H+1/J+1, comparer à coût identique sans conflit, à la durée et à l’histogramme, et masquer les détails du conflit à support constant. Pas de score de marché.
