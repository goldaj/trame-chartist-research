# Grammaire hebdomadaire : deux sommes ne sont pas un ordre
Le token (moyenne, contraste deux contre deux) équivaut exactement aux sommes des deux paires. Permuter à l'intérieur de l'une ou des deux paires le laisse inchangé, même sans changer de phase calendaire.

| Encodage | Signatures / 81 mots | Mots avec signe récent ambigu | Mots avec alternance ambiguë |
|---|---:|---:|---:|
| Sommes des paires | 25 | 63 (77,8 %) | 9 |
| + signe le plus récent | 45 | 0 | 6 |
| Suite ordonnée brute | 81 | 0 | 0 |

La ponctuation minimale (signe le plus récent) résout aussi l'ordre du premier couple, sans reconstituer le second. Le signe récent n'est pas le signe futur ; l'alphabet général retient davantage de structure, pas nécessairement de signal. Le [pilote J+1](../20261212_d1_weekly_chord/REPORT.md) a testé une phase sous compression, pas toutes les formulations hebdomadaires. Un prochain test comparant des gains d'ordre doit opposer compression, signe récent seul et suite ordonnée, et inclure une permutation interne cas par cas qui casse réellement l'ordre. Aucune nouvelle prévision ou réglage ici. Rejeu `python check.py`.
