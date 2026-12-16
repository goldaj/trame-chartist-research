# D1 — Normaliser l’amplitude par les sept derniers jours dégrade la prévision d’amplitude

| Bras | Erreur absolue moyenne 2020 | 2021 | RMSE 2020 | 2021 |
|---|---:|---:|---:|---:|
| Médiane TRAIN constante | **181,03** | **208,92** | 348,71 | 307,81 |
| Médiane des sept derniers jours | 185,02 | 232,22 | 357,69 | 317,96 |
| Token brut, figé | 198,86 | 213,28 | 345,09 | **291,08** |
| Token brut, mis à jour après clôture | 197,37 | 211,50 | **344,91** | 291,14 |
| Token relatif, figé | 199,52 | 248,33 | 360,87 | 329,34 |
| Token relatif, mis à jour après clôture | 199,68 | 248,02 | 361,03 | 329,51 |

Les erreurs sont ramenées à la **même grandeur**, en points de base du rendement logarithmique absolu. La médiane TRAIN garde la meilleure erreur absolue moyenne, et le découpage brut fait mieux en erreur quadratique, qui accentue les écarts extrêmes. La mise à jour des compteurs absolus réduit le MAE de **0,75 % et 0,83 %** face à la même grammaire figée, sans gagner contre la médiane; les tokens relatifs n’ajoutent aucun avantage robuste. Cette mesure n’est ni le taux de succès du token exact ni l’orientation du BTC.

366 et 365 jours, tous avec les sept réponses passées disponibles. Chaque token conserve sa normalisation d'origine dans la mémoire, et un choc artificiel sur tout 2021 ne modifie pas les prévisions antérieures ni la première prévision de l’année. Direction TWIN inchangée, contrôle UTC passé, réserve fermée. `PYTHONPATH=. python check.py frozen_loader.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
