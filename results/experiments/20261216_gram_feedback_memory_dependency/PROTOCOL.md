# GRAM — Fenêtre de mémoire et dépendance aux anciennes réponses

Hypothèse structurelle : deux historiques partageant le même suffixe de W réponses et les mêmes entrées produisent le même état si les résidus sont calculés par rapport à une référence fixe, indépendante de l'état. Une fenêtre de W résidus ne donne pas cette garantie si le résidu est calculé par rapport à la propre prévision précédente.

Fixture figée : W=1, référence 1/2 ; communautés A et B avec une unique vérité préhistorique différente (0 contre 1), puis 12 réponses identiques égales à 0. Premier cas : pred=1/2+dernier résidu/2, résidu=y−1/2. Deuxième : même prévision, résidu=y−pred. Arithmétique rationnelle exacte. Troisième : décodeur binaire p=1 si le dernier résidu est non négatif, 0 sinon ; amorce avec le résidu de la prévision commune initiale p=0, puis mêmes vérités. Contrôle : exécuter deux fois avec préhistoire identique. Pour W∈{1,2,3,5}, vérifier exhaustivement sur les suffixes binaires de W éléments l'égalité des états fixes malgré des préhistoires opposées. Prédire avant de lire/attribuer la prochaine vérité dans tous les cas.

Publier les résultats synthétiques, sans marché et sans réserve. Aucun score de prévision, aucun changement de stratégie ni de modèle déployé.
