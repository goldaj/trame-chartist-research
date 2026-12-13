# D1 : aucun avantage directionnel des niveaux ronds

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/`, puis sur un fil CPU avec `PYTHONPATH=$PWD` exécuter `python research/trame_parallel/valid_midnight_marker.py && python check.py`. Fixtures de translation, causalité (labels du mois évalué modifiés) et repli exact réussies.

| Grille ajoutée | Précision équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| Aucune, TWIN | 54,521 % | 0,247736 | — |
| Ronde en dollars | 54,241 % | 0,247496 | 77 / 80 |
| +¼ de cellule | 53,919 % | 0,247470 | 102 / 113 |
| −¼ de cellule | 54,521 % | 0,247777 | 64 / 63 |
| ½ cellule | 54,267 % | 0,247653 | 89 / 92 |
| Phase calée à la première ouverture | 53,826 % | 0,247613 | 88 / 100 |

1 826 jours communs, 1 706 ajustables, seuil de décision inchangé. La grille ronde perd −0,279 point contre TWIN (IC95 mensuel [−1,467 ; +0,869]), et chacun des quatre écarts appariés avec grille témoin inclut zéro. Le Brier légèrement meilleur ne distingue pas la grille ronde, +¼ améliore davantage le Brier tout en prédisant moins bien la direction. Le témoin à l'ouverture partage le pas de l'échelle USD et n'est donc pas invariant à toutes les conversions : il isole seulement la phase locale. Cet essai ne mesure pas un afflux d'ordres sur les niveaux ronds. Aucun choix d'une phase sur ces scores, aucune réserve consultée.
