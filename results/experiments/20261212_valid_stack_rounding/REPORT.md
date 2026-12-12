# Le même automate ne produit pas les mêmes mots sous tous les arrondis

[Protocole](PROTOCOL.md) · [Code](check.py) · [Grammaire d’origine](../20261212_gram_signed_survivor_stack/REPORT.md). **43 825 bougies brutes** closes depuis le 1er janvier 2017, limite pré-2022 de la source ; ce ne sont pas 43 800 origines de score.

| Arrondi des corps | Corps nuls | Frontières | Mêmes dates / mêmes tokens que 1 bp |
|---|---:|---:|---:|
| 0,1 bp | 79 | 5 715 | 5 489 / 5 276 |
| 1 bp | 447 | 5 681 | 5 681 / 5 681 |
| 5 bp | 2 170 | 5 490 | 4 799 / 4 103 |

Sur les dates communes, tous les signes de fermeture coïncident ; c'est l'instant et surtout la durée du fragment précédent qui bougent. Seuls **72,22 %** des tokens à 1 bp sont reproduits strictement à 5 bp. La fixture montre comment l'arrondi transforme deux dépassements en une égalité et supprime la fermeture. Le nombre d'émissions seul masque ce changement. Aucun score prédictif, optimisation de granularité ou nouveau décompte de grammaire.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_stack_rounding/check.py results/experiments/20261212_gram_signed_survivor_stack/check.py`.