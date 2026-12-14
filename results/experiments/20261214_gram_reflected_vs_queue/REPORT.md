# GRAM · La pile et la file coupent des mots différents à contenu identique

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et exemples](metrics.json). Sur 65 536 mots synthétiques, la pile coupe 5 296 mots (8,08 %), la file 5 292 (8,07 %), le multiensemble 12 228 (18,66 %).

- 3 764 mots sont exclusifs à la pile, 3 760 à la file.
- Sur 1 532 doubles émissions, 304 (19,84 %) ferment à des moments différents ; comparer le nombre d’émissions manquerait ce changement de frontières.
- Sur 3 172 mots, le contenu seul ferme et aucun ordre ne ferme. Exemple pile : `[-2,-2,-2,-1,1,2,2,2]`. File : `[-2,-2,-2,-1,2,2,2,1]`.

Contrôle préfixe réussi pour chaque émission. Un futur essai doit maintenir le témoin de contenu et séparer effet de calendrier des frontières et effet de forme à front égal. Ceci est une distinction constructive, pas une mesure de prévision BTC. `python check.py`.
