# D1 — L'accélération des votes horaires ne stabilise pas le vote quotidien

| Route J+1 | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| Vote de trois experts | **62,675 %** | 52,073 % |
| Accélération de p − seuil H1 | 57,442 % | 51,471 % |
| Niveau des mêmes 24 heures | 60,628 % | 53,102 % |
| Accélération inversée (témoin) | 58,719 % | 54,361 % |

Il y a 95 et 82 origines de désaccord avec le support horaire. L'accélération corrige 13/19 erreurs du vote majoritaire et introduit 34/21 erreurs nouvelles. Le témoin qui échange les deux demi-journées fait mieux. Le 60,628 % du témoin de niveau en 2020 reste en dessous du vote déjà connu sur les mêmes journées et ne tient pas en 2021; intervalle apparié vs TWIN en 2020 [−1,77 ; +9,74] points. Ce n'est pas un nouveau seuil validé. La valeur de TWIN et la majorité reproduisent exactement le comparatif parent.

La bande horaire épinglée ne fournit ici que des prévisions et leurs seuils, aucune réponse horaire n’entre dans les filtres. UTC vérifiée. Aucune réserve ouverte. `PYTHONPATH=. python check.py frozen_pressure.py . frozen_parent.py frozen_loader.py`, [références d'entrées](../20261216_valid_j1_h1_feedback_lone_volume/REPORT.md). Les colonnes de corrections/dégâts du script prennent la majorité comme repère. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
