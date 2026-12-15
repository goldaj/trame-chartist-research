# GRAM : le sens des boucles discrimine plus que leur amplitude

En fixant départ et arrivée à 0, énumération exacte de 243 mots de longueur 7 sur {−1, 0, +1}. Le multiensemble des états et celui des arêtes non orientées forment 63 classes. La circulation **signée** en sépare 20 (108 mots concernés), son **amplitude seule** une (8 mots concernés). Exemple : `0,+,−,0,+,−,0` et son inverse ont mêmes états et arêtes mais +6 et −6 unités de circulation. Le contrôle par inversion passe pour tous les mots ; sur deux symboles toute boucle a un score nul, puisque chaque franchissement doit être compensé par un retour.

Rejeu : `python check.py`. Aucun prix ni résultat prédictif ; la note [H+1](../20261215_h1_signed_ternary_circulation/REPORT.md) teste la transférabilité et ne valide pas de gain.