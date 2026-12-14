# GRAM · Relier les deux derniers corps n’est pas toujours fusionner deux composantes

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et exemples](metrics.json). 100 000 suites ordonnées de cinq intervalles. Arête de graphe seulement si l’intersection a une longueur positive ; un contact ne relie pas.

| Premier front | Nombre de suites |
|---|---:|
| Même date dans les deux règles | 18 398 |
| Pont local seulement | 6 850 |
| Fusion globale seulement | 7 924 |
| Les deux, fusion globale d’abord | 276 |
| Aucune | 66 552 |

**15,05 % changent de front** en passant de l’adjacence locale à la connexité globale sur ce corpus synthétique. Exemple local sans fusion : `[0,1], [0,2], [0,1], [1,2], [0,2]`. Le dernier corps touche les deux précédents avec une largeur positive, mais ils appartiennent déjà à la même composante via le deuxième corps. À l’inverse, un nouveau corps peut connecter deux composantes sans toucher deux précédents disjoints. Les règles coïncident à trois corps, pas en général. Les préfixes reproductibles ont été vérifiés.

Un test ultérieur doit conserver le simple pont comme témoin, dénombrer les composantes avant la fusion, et rapporter la couverture et l’âge du mot séparément des résultats. Les mots synthétiques n’imposent pas de continuité au changement de bougie, ne prouvent pas que les données réelles ont ces fréquences, et ne donnent aucun score BTC. `python check.py`.
