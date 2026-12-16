# H+1 · Découper après restitution ne bat pas CUT sur les deux lots

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Coupure après repli puis rebond | 55,969 % | **54,129 %** |
| Miroir haussier puis repli | 55,884 % | 53,619 % |
| Grille horaire fixe | 56,146 % | 53,534 % |
| Coupures tournées de quatre pas | 56,004 % | 53,633 % |

Le changement de token est fréquent (5 438 et 5 364 contre la rotation), mais la coupure crée 462 erreurs pour 389 corrections en 2020. Elle en crée 781 pour 808 corrections en 2021 : +0,322 point, avec intervalle à 95 % par blocs mensuels de −0,716 à +1,370. Brier quasi identique cette année-là ; plus mauvais en 2020. Le seuil dépend exclusivement des 12 pas déjà clôturés, et les 13 prix sont tous strictement antérieurs à l’origine. Le témoin circulaire ignore le premier marqueur tourné, où aucune frontière interne n’est admissible. L’observation de 2021 ne justifie pas un nouveau réglage à partir de ces résultats.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json). `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, mêmes artefacts gelés que la [grammaire précédente](../20261216_h1_forecast_symbol_conditioned_tokens/REPORT.md). Réserve fermée.
