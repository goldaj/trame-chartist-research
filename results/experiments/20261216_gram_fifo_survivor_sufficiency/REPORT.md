# GRAM — L’âge FIFO n’apporte pas la même information que l’âge LIFO

FIFO conserve exactement les **K derniers signes dans le sens du solde**, où K est le solde en valeur absolue. Donc son nombre de signes anciens vaut `max(0, K − nombre de signes récents dans le sens final)`. LIFO conserve au contraire la dernière montée à chacun des niveaux 1 à K du cumul remis dans le sens final : une montée plus récente remplace l’ancienne dès qu’une descente l’annule.

Sur **59 049 séquences** de dix signes : les positions survivantes diffèrent dans 27 942 cas, le nombre de signes anciens dans 17 622 et le token ancien/récent/égal dans **14 422**. Le couple solde/compte récent détermine toujours le compteur FIFO, mais laisse **44 / 91** cellules ambiguës pour le compteur LIFO. Ordre des positions vérifié : chaque survivant FIFO est au moins aussi récent que son vis-à-vis LIFO.

Exemple : `--0++000+0` et `--+++000+-` ont un solde +1, un seul « + » dans la seconde moitié et gardent la position 9 en FIFO (indices 1 à 10). En LIFO, le premier garde la 9 et le second la 5.

Conclusion pratique : à côté de la file FIFO, la bonne ablation pour l’âge LIFO est un témoin simple basé sur **solde et compte récent**, à alphabet de même taille ; ne pas supposer que FIFO est une permutation échangeable. Le test H1 précédent ne montre pas de bénéfice de marché, et cette fixture n’en mesure aucun. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Essai H1](../20261216_h1_reversal_cancellation_age/REPORT.md).
