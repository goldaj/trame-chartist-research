# GRAM · Lire un FORMCUBE avant sa fermeture

Le parseur retourne deux nombres pour chaque **préfixe déjà observé** : combien de suites hypothétiques ferment à neuf lettres, et combien ferment à douze. Une fermeture à neuf empêche toute fermeture à douze dans le même fragment. Les nombres sont calculés par addition des trois lettres possibles, sans jamais lire la suite réalisée. Ce ne sont pas des probabilités estimées sur le marché.

À sept lettres, **474 préfixes sur 2 187** peuvent encore se fermer (21,67 %), et 1 713 ne le peuvent plus. Le couple **AAABBBA / AABBABA** a les mêmes comptes, la même longueur et les mêmes extrémités. Le premier n’a aucune continuation admissible ; le second en a deux vers le palier long. La signature ne se réduit donc pas à l’âge et à la composition.

Une expérimentation à H+1 peut partir d’origines et d’âges de préfixe fixés à l’avance, conserver la même cible, comparer les masses de continuation à âge/composition seuls, et rapporter séparément les états impossibles, encore viables et déjà clos. Ne pas traiter les complétions uniformes comme des probabilités du BTC. Aucun ajustement, prix ou score ici.

Recensement synthétique complet et deux relectures identiques. Reproduction : `PYTHONPATH=. python research/trame_parallel/gram_formcube_open.py`.
