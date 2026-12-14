# VALID — Une courbe complète mais ancienne peut tromper plus qu’un état partiel

482 variations de taux réels 5/10/30 ans avant la rupture méthodologique. On omet artificiellement certaines maturités, en sept phases définies avant calcul. Les taux eux-mêmes ne sont pas simulés ; les retards, oui.

| Règle | Arêtes strictes | Contradictions avec l’édition courante | Cycles |
|---|---:|---:|---:|
| Dernière date commune par paire | 8 408 | 1 352 (16,08 %) | 117 |
| Dernière valeur par maturité | 8 671 | 1 302 (15,02 %) | 0 |
| Dernière édition commune à toutes | 8 405 | 2 028 (24,13 %) | 0 |
| Uniquement les paires de l’édition courante | 6 010 | 0 | 0 |

Le cas complet ancien ne crée pas de cycle, mais confond souvent ancien et présent. L’état partiel supprime les contradictions par construction, en laissant davantage de paires sans comparaison. Ce n’est ni une reconstruction des trous véritables ni une estimation de l’efficacité des taux réels pour TRAME. Les sept phases répètent les mêmes dates, elles ne sont pas sept échantillons indépendants. Aucun score BTC, aucune horloge intrajournalière inventée.

Gel `f2470fadeb712cd48e88f3d1c27bb037c2ee03f8`. Rejeu `python run.py REAL_2020.xml REAL_2021.xml` (NumPy).
