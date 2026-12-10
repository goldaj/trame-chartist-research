# VALID · L’unicité se vérifie sans énumérer toutes les solutions

Les chemins augmentants, suivis du test de cycle dans le graphe contracté, concordent avec l’énumération à deux certificats sur **46 656 mots de six lettres** et **2 500 mots de douze lettres**. À six : 3 956 solutions uniques, 5 688 appariements multiples, 37 012 impossibles. Un cycle alternant permet d’échanger arêtes choisies et non choisies ; réciproquement, deux appariements parfaits distincts diffèrent sur au moins un tel cycle. La méthode n’a donc pas besoin de compter toutes les solutions. Aucun prix analysé et aucun résultat prédictif.

Rejouer : `PYTHONPATH=. python research/trame_parallel/valid_deadline_unique.py`. Deux sorties identiques.
