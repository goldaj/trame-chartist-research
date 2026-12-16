# H+1 — Rendre le vote cinq minutes moins dépendant de la grille ne suffit pas
Sur les mêmes 8 760 cibles par an, les deux demi-heures s’accordent chacune sur les cinq phases seulement **439 fois en 2020 (5,01 %) et 584 en 2021 (6,67 %)**. Le modèle garde un état ambigu plutôt que d’inventer un vote neutre.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT | 56,830 % | 53,807 % |
| États stables et ambigus | 56,725 % | 53,440 % |
| Phase zéro M5 | 55,929 % | 53,327 % |
| Déplacements | **56,879 %** | **53,823 %** |

L’état de phase rend le vote M5 moins mauvais, mais perd face à CUT les deux années ; Brier plus mauvais que CUT, avec un intervalle par mois excluant zéro en 2021. Les rotations sont un contrôle de découpage sur des incréments déjà clos, pas de prétendues bougies réellement négociées. Le code reproduit la phase zéro du parent et conserve le déplacement pour toutes les rotations.

Rejeu un fil sous verrou H1 : `PYTHONPATH=. python check.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Parent](../20261216_h1_minute_halves_vote/REPORT.md). Réserve fermée.
