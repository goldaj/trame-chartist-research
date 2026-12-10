# GRAM · Un motif revient avec une insertion localisable

`0010011` et `0010101` ont mêmes bords, mêmes effectifs et même première suppression intérieure possible (position 7 du mot). Dans le premier, supprimer l’un ou l’autre des deux derniers 1 de la seconde moitié redonne `001` : ambigu. Dans le second, seul le 1 intérieur de `0101` peut être retiré. Le second seul ferme strictement. Sur 43 648 mots, 4 932 fermetures strictes contre 13 912 en acceptant l’ambiguïté ; les premières coupes s’étalent de 7 à 15.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/gram_unique_insertion_echo.js) · [Métriques](metrics.json). Deux exécutions identiques, aucun prix ou fit. Un port utile doit comparer l’insertion unique à la répétition exacte et à la suppression ambiguë sur même masque, et tester le symbole inséré sans en faire un prétexte pour choisir les dates de prévision.
