# VALID · La mémoire des désaccords coupe le mauvais vote, sans créer de gain en 2021

| Sélection de la majorité J+1 | BA 2020 | Réparations / torts | BA 2021 | Réparations / torts |
|---|---:|---:|---:|---:|
| TWIN seul | 56,65 % | 0 / 0 | **55,70 %** | 0 / 0 |
| Majorité systématique | 62,68 % | 34 / 14 | 52,07 % | 5 / 18 |
| 4 derniers désaccords, mémoire globale | 60,42 % | 20 / 7 | **55,70 %** | 0 / 0 |
| 12 derniers désaccords, mémoire globale | 61,13 % | 25 / 9 | **55,70 %** | 0 / 0 |
| 4 derniers désaccords, même signe TWIN | 59,56 % | 17 / 8 | 55,42 % | 0 / 1 |
| 12 derniers désaccords, même signe TWIN | 59,32 % | 16 / 8 | 54,63 % | 1 / 5 |

Le filtre global refuse les 23 bascules de 2021 : il évite les 18 torts, mais rate aussi les 5 seules corrections du menu. Les fenêtres par signe ne transfèrent pas mieux ; à 12 désaccords, elles coûtent 1,07 point face à TWIN (intervalle par mois −1,96 à −0,26). Dépasser 60 % sur le lot 2020 déjà connu reste exploratoire ; les intervalles fournis ci-joint portent sur les **différences** face à TWIN, pas sur la borne absolue de confirmation. On n’a pas confirmé le seuil.

Le contrôle causal change uniquement les résultats fournis à la mémoire après une coupure, sans effet sur les décisions qui précèdent. Les résultats des désaccords refusés sont admis après clôture, comme ils restent observables sans adopter leur prévision. Il faut une source qui apporte des corrections distinctes, pas seulement couper l’exposition à ce vote (voir [son plafond exact en 2021](../20261216_valid_j1_majority_menu_ceiling/REPORT.md)). Précontrôle UTC passé, réserve intacte.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](results.json). Même appel que [le diagnostic source](../20261216_valid_j1_majority_shift_decompose/REPORT.md), avec `check.py pressure.py . parent.py loader.py` depuis la racine des données qualifiées et `PYTHONPATH=.`.
