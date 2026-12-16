# H+1 · La médiane roulante est utile, pas la mise à jour supplémentaire

| Prévision de l’amplitude absolue (MAE, en points de base) | 2020, 8 736 h | 2021, 8 760 h |
|---|---:|---:|
| Médiane TRAIN constante | 32,231 | 43,840 |
| Médiane des 24 dernières heures closes | 29,973 | 41,051 |
| Facteur global figé | 29,949 | **41,020** |
| Facteur global mis à jour à chaque réponse | 30,022 | 41,156 |
| Facteur par rythme figé | **29,944** | 41,024 |
| Facteur par rythme mis à jour à chaque réponse | 29,995 | 41,136 |

Le témoin qui incorpore déjà chaque nouvelle amplitude dans sa fenêtre réduit l’erreur d’environ **7,0 % et 6,4 %** par rapport à la constante TRAIN. Apprendre un facteur de plus après chaque clôture ne l’améliore pas. Le meilleur facteur figé fait gagner moins de 0,10 % de MAE face à la médiane 24 h et ne bat pas son RMSE. Les deux facteurs adaptés dégradent l’erreur absolue sur les deux lots. La mutation des amplitudes futures confirme que les prévisions antérieures restent intactes. CUT est inchangé : 56,826 % / 53,807 % de direction équilibrée sur ces cohortes. Aucun nouveau score de token exact.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json). Réexécuter `PYTHONPATH=. python check.py frozen_loader.py` sur les mêmes artefacts gelés que le [chargeur préquentiel](../20261216_valid_j1_mae_decoder_replay/REPORT.md). Réserve fermée.
