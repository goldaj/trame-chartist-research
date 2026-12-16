# VALID — Rééquilibrer le gain du routeur J+1 évite des erreurs, mais ne trouve pas les bonnes bascules

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | 55,698 % |
| Routeur original | 58,048 % | 54,280 % |
| Routeur pondéré par les classes récentes | 57,745 % | 55,430 % |
| Même pondération, retard de 7 jours | 57,916 % | 55,430 % |
| Même pondération, experts tournés | 57,494 % | 55,951 % |

La pondération coûte −0,303 [−2,083 ; +1,096] point face à l’original en 2020 et gagne +1,151 [0,000 ; +2,671] en 2021. Mais en 2021 le routeur passe de sept bascules à **une seule**, qui dégrade TWIN (0 réparation, 1 dégradation). Il n’apporte pas de choix prédictif supplémentaire ; rappel du [budget précédent](../20261216_valid_j1_router_repair_damage_budget/REPORT.md), atteindre 60 % dans ce lot aurait demandé au moins seize bascules parfaites avec le même menu. En 2020 21 réparations pour 20 dégradations et Brier 0,24409 contre TWIN 0,24326. Pas de promotion face aux témoins.

Précontrôle UTC et mutation des étiquettes futures réussis, originale reproduite, mêmes 366+365 jours. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py pression.py volume.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Parents épinglés dans le code. Réserve fermée.