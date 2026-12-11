# VALID · Persistance des premières frontières lexicographiques

[GRAM](../20261211_gram_lyndon_clock_desync/REPORT.md). Contrôle indépendant par énumération de tous les préfixes lexicalement inférieurs à tous leurs suffixes propres non vides. Sur mots binaires de longueur initiale 1–12, les longueurs concordent avec la boucle de GRAM. Parmi **14 886 prolongements d'une frontière propre**, 14 257 la conservent et 629 la perdent ; aucun n'a une autre frontière propre. Deux exécutions identiques.

La variante perte d'une seule horloge ferme 5 860 fois ; équilibre synthétique 2 930 directions / 2 930 amplitudes. L'horloge perdue reçoit toujours un bit haut (zéro exception). Détail descriptif sur lettre de fermeture : 1 676 avec 2 (seule direction haute) et 1 676 avec 0 (seule amplitude haute) ; 2 508 avec 3 (deux bits hauts), répartis 1 254 / 1 254. La dernière lettre identifie l'horloge dans **57,20 %** des fermetures (les cas à un seul bit haut) et ne suffit pas dans les autres. Le même histogramme peut fermer ou ne pas fermer dans 125 classes ; contre-exemple 00100002 contre 00021000, clôture seulement pour le premier.

Pour le rejeu marché, distinguer la frontière dépendant de l'ordre et l'identité de la voix, et comparer sur même masque à la dernière lettre. Inclure un témoin qui n'encode l'identité que si les deux bits sont hauts et qui utilise sinon la lettre. Aucun score mkt n'est inféré de la symétrie synthétique.

[Code](../../../research/trame_parallel/valid_lyndon_boundary_persistence.py) · [Métriques](metrics.json).
