# J+1 — Allonger la mémoire ne stabilise pas le candidat pression

| Fenêtre de résidus, BA % | 2018 | 2019 | 2020 | 2021 |
|---|---:|---:|---:|---:|
| TWIN | 49,917 | 52,500 | 56,652 | 55,698 |
| 30 jours | 48,251 | 55,774 | 54,999 | 50,790 |
| 180 jours natifs | 47,628 | 52,700 | 60,260 | 51,417 |
| 365 jours | 47,140 | 51,053 | 57,311 | 54,104 |
| 730 jours | 49,520 | 52,001 | 57,759 | 53,078 |
| Témoin tourné 180 jours | 47,095 | 49,525 | 56,475 | 52,059 |

Le maximum tourne (730, 30, 180, 365 jours), et **aucune des quatre variantes ne bat TWIN en 2018 ou 2021**. Le résultat 60,260 % de 2020 est le score natif déjà connu, reproduit, pas une nouvelle réussite. En 2021, 365 jours gagne +2,687 points face à 180 jours mais IC [−1,051 ; +6,527], toujours −1,594 point vs TWIN. En 2019, 30 jours améliore le Brier face à 180 jours, mais perd sur cette mesure en 2018 et 2021. Pas de choix de fenêtre ni de bascule rétrospective.

Initialisations 345 et 1 075 origines ; fenêtres maximales bornées par l'historique effectivement disponible. La boucle ne redémarre pas à l'intérieur de chaque bloc de deux ans, ce qui explique le léger écart du natif 2019 face au [rejeu qui redémarrait par année](../20261216_d1_pressure_early_frozen_replication/REPORT.md). Même TWIN, même population intégrale, preuve exploratoire seulement. Précontrôle UTC sur trois dates et fixture du parent passés. `PYTHONPATH=. OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py parent.py loader.py` depuis racine des données gelées avec chemins adaptés. Réserve fermée.