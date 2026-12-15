# H+1 — Le réseau plus large ou plus entraîné ne bat pas CUT

Mêmes champs de retours dans la plage passée, 17 520 heures par lot et deux graines appariées. Chaque ligne réseau est la moyenne des probabilités des deux graines, avant seuil.

| Précision directionnelle équilibrée | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT | **57,27 %** | **55,31 %** |
| Logistic (100 pas) | 56,63 % | 54,89 % |
| 4 unités × 30 pas | 56,95 % | 54,81 % |
| 4 unités × 180 pas | 56,65 % | 54,86 % |
| 24 unités × 30 pas | 56,67 % | 54,82 % |
| 24 unités × 180 pas | 56,74 % | 54,87 % |

Sur le lot récent, les quatre différences réseau face à CUT ont un intervalle mensuel entièrement négatif ; sur l’ancien lot, les quatre intervalles contiennent zéro. Le Brier est moins bon que CUT dans chaque bras. Les 180 pas consomment environ 0,06 s CPU par graine à 4 unités et 0,16–0,18 s à 24 unités, inférences intermédiaires comprises, hors lecture. Augmenter juste cette capacité ou durée ne compense pas la faiblesse du signal de la grammaire sur ces deux lots ; ce petit réseau ne tranche pas pour d’autres corpus ou architectures.

Le score du pilote linéaire est reproduit ; données, chronologie et réserve inchangées. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats par graine](metrics.json).
