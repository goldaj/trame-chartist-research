# GRAM : les pas neutres débloquent les passages de relais précoces

Sans pas neutre, aucun des 256 scénarios à quatre pas n’émet ; avec pas neutre, **120/6 561 (1,83 %)** émettent, dont 36 dès le troisième pas. À six pas, **28/4 096 (0,68 %)** en binaire et **31 928/531 441 (6,01 %)** en ternaire. Les distributions sont synthétiques : changer l’alphabet change aussi les poids des trajectoires, ce n’est pas un gain de couverture marché.

À six pas ternaires, le témoin durée/valeurs finales reste ambigu dans 60 cellules sur 70 ; ajouter les histogrammes laisse **218 cellules ambiguës sur 302**. Ajouter la suite des signes de l’écart fait tomber l’ambiguïté à **zéro** : le token peut être reproduit en aval avec un automate sur cette seule suite. Les **19 818** remplacements de suffixe testés ne modifient pas les émissions précédentes. Aucun fit, marché, label ou score prédictif.
