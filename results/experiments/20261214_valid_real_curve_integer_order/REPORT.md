# VALID — Une courbe de taux réel ne donne pas toujours cinq rangs distincts

**482 variations** de courbes Treasury 5/7/10/20/30 avant le changement de méthode. Les scénarios ±1 ou ±2 pb sont des marges **simulées** autour des variations archivées, pas des erreurs de mesure établies.

| Marge | Jours avec ordre strict réalisable | Jours avec un maximum garanti | Jours où 10 ans est garanti au maximum | Permutations admises à tort par le témoin par paires |
|---|---:|---:|---:|---:|
| Aucune | 77 | 279 | 21 | 0 |
| ±1 pb | 396 | 30 | 1 | 14 346 |
| ±2 pb | 482 | 9 | 0 | 16 161 |

Ouvrir les intervalles peut **rendre possible** un ordre strict qui n’existait pas avec des égalités nominales, tout en supprimant la possibilité de **garantir** le classement. À ±1 pb, 86 jours n’admettent aucun ordre complet mais admettent au moins un maximum unique possible ; sur les 482 dates, 475 n'ont pas un ordre strict unique. Un seul candidat possible au rang supérieur n’est pas nécessairement garanti : des valeurs ex æquo restent possibles.

Bon garde-fou pour le token macro : conserver les ex æquo, dater le calcul et n’encoder que le sous-ordre nécessaire, plutôt que forcer un classement. Aucune hypothèse de révision réelle, aucun label ni fit. Gel `fce45c6fa4ee23c71a935556fe46b693bd71d30c`, rejeu `python run.py REAL_2020.xml REAL_2021.xml` (NumPy).
