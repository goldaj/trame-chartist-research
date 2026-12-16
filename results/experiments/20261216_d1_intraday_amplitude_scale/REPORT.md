# J+1 · Les bougies horaires n’améliorent pas l’erreur absolue d’amplitude quotidienne

| MAE, points de base | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| Médiane TRAIN (support apparié) | **180,942** | **208,981** |
| Médiane roulante 7 jours | 185,021 | 232,222 |
| Amplitude calculée sur les 24 h closes, facteur figé | 185,221 | 218,689 |
| Amplitude calculée sur les 24 h closes, facteur mis à jour | 185,400 | 220,388 |
| 6 heures finales, facteur figé | 195,645 | 235,311 |
| 6 heures finales, facteur mis à jour | 197,836 | 239,573 |

La dispersion 24 h améliore l’erreur quadratique en 2021 face à la médiane TRAIN (302,152 contre 307,984 bp), mais pas l’erreur absolue, et ne reproduit pas ce gain quadratique en 2020. Se limiter aux six heures finales dégrade les deux métriques sur les deux lots. La mise à jour après clôture n’aide aucune échelle dans cette expérience. Contrôles UTC et mutation des réponses futures réussis. TWIN est inchangé : 56,652 % et 55,698 % équilibrés sur ces cohortes, pas de nouveau score de token.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json), mêmes artefacts gelés que le [comparatif de décodeurs](../20261216_valid_j1_mae_decoder_replay/REPORT.md). `PYTHONPATH=. python check.py frozen_loader.py`. Réserve fermée.
