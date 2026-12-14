# J+1 — Le ratio synthétique fait mieux que la paire native dans cette tête simple

Précision équilibrée, à dénominateurs identiques et repli sur TWIN (365/366 et 361/364 jours avec fenêtre complète).

| TRAIN → MONITOR | TWIN | Natif | Synthétique | Natif retardé | Consensus |
|---|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 56,696 % | 56,754 % | 57,964 % | 56,429 % | 57,079 % |
| 2017–19 → 2021 | 55,838 % | 54,996 % | 56,914 % | 56,376 % | 55,582 % |
| 2020 → 2021 | 55,838 % | 52,419 % | 53,543 % | 53,274 % | 54,117 % |

Le synthétique sur train long répare **15/17** erreurs et en ajoute **10/13** (2020/21 respectivement). Bornes appariées basses à 95 % du gain : **−1,010 / −0,565 point**. Son Brier vaut **0,24168 / 0,24870**, contre **0,24293 / 0,24999** TWIN. Les voix native et synthétique diffèrent sur 14 puis 19 dates avec train long, 30 avec train 2020. Les deux années à gain ponctuel ne prouvent pas que la source soit informative en dehors de ce protocole ; le témoin natif décalé bat aussi TWIN en 2021. Aucun résultat de confirmation ; réserve fermée.

Rejeu : `python replay.py ETHUSD_60_pre2022.csv XBTUSD_60_pre2022.csv ETHXBT_60_pre2022.csv D1_REFERENCE.npz`. Empreintes contrôlées ; agrégats seulement. Voir aussi les [métriques](metrics.json).
