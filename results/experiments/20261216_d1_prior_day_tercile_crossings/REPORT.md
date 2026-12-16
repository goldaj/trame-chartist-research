# J+1 — Traverser les niveaux de la veille ne donne pas une meilleure direction

| BA directionnelle | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Déplacement signé | **57,765 %** | 51,751 % |
| Occupation sans chemin | 55,033 % | 51,711 % |
| Traversées réelles de la zone D−2 | 55,079 % | 53,958 % |
| Même occupation, chemin permuté | 54,842 % | 53,718 % |

366 + 365 jours, toujours à support commun. Le nombre de traversées est non nul sur 167 puis 156 jours ; la permutation change 89 puis 79 tokens. Elle visite 24/26 états contre 27/29 pour les vraies traversées : budgets nominaux identiques, capacité effective proche mais non égale. L’écart à TWIN est négatif sur les deux lots, les deux intervalles incluant zéro. En 2020 la probabilité est légèrement meilleure en Brier (0,239115 contre 0,243257, gain apparié [0,001039 ; 0,007475]), mais l'effet ne se reproduit pas en 2021 (0,251504 contre 0,249911). Pas de promotion. Ceci évalue seulement cette définition causale univoque, sans preuve générale concernant les niveaux contextuels.

Précontrôle UTC local avec trou et bascules d’heure, mutation d’une future étiquette, fixture avec même exposition mais ordre différent ; amorce 1 075 jours, mémoire 180. Rejeu un fil CPU `python check.py parent.py loader.py`, [parent](../20261215_d1_minute_ordinal_displacement_conflict/check.py) `df9c2a3a0cd61f89b92cf905e40bbf066bf4a72b`, chargeur `10c6180e85ec6d893f128f902da9568d4825835b`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Réserve fermée.
