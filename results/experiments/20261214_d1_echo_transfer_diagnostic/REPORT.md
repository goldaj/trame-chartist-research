# J+1 · Le témoin somme perd son avantage même à composition comparable

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

Le [témoin somme de 2020](../20261214_d1_ordinal_echo_fit/REPORT.md) corrige 18 de ses 25 bascules (72 %), contre 6 sur 18 en 2021 (33,33 %). Tous les cas sont sous la médiane TRAIN de la marge TWIN et tombent dans deux cellules déjà prévues :

| Cellule | 2020, corrigées / bascules | 2021, corrigées / bascules |
|---|---:|---:|
| TWIN baisse, somme négative | 12 / 17 | 5 / 12 |
| TWIN hausse, somme positive | 6 / 8 | 1 / 6 |

Les deux cellules existent les deux années. Pondérer chaque cellule par son effectif minimum commun (12 et 6) laisse **72,06 % et 33,33 %** de corrections. Le changement de mélange entre ces deux cellules n’explique donc pas l’échec du transfert. Il n’y a pas ici de preuve de rupture du marché : 43 bascules au total, ni appariement par mois ou volatilité, ni équivalence des distributions à l’intérieur des cellules. Ce calcul compare des proportions d’erreurs corrigées parmi les décisions changées, pas la précision équilibrée.

Le modèle, le seuil, les fronts et les fenêtres ont été rejoués sans changement. Les résultats d’évaluation restent 59,379 % contre 56,696 % TWIN en 2020, et 54,153 % contre 55,838 % TWIN en 2021. Ne pas sélectionner une cellule de cette table pour réajuster ce lot. Aucun prix, prévision par cas, prochaine date réservée ni ordre. Rejeu : `python check.py DOSSIER_MINUTES TWIN.npz`.
