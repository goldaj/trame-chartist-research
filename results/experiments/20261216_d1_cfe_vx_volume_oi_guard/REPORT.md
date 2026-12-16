# D1 — Premier test CFE : pas de gain répété avec volume et intérêt ouvert

| Filtre de l’expert pression sur les mêmes origines | 2020 direction | 2021 direction |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Pression sur support, sans signal CFE | **60,260 %** | 51,417 % |
| Activité en hausse + intérêt ouvert en baisse | 59,298 % | 53,745 % |
| Règle identique avec une édition de retard | 57,705 % | 53,758 % |
| Activité seule en hausse | 58,285 % | 52,327 % |
| Intérêt ouvert seul en baisse | 58,996 % | 53,985 % |
| Rapport volume / intérêt ouvert en hausse | 58,113 % | 52,608 % |

La règle jointe répare **13** décisions et en dégrade **4** en 2020 ; en 2021, elle répare **2** et dégrade **9**. Son léger gain Brier 2021 (0,249644 vs 0,249911) ne répare pas les directions. Elle n’améliore pas le contrôle pression sans filtre en 2020 et ne fait pas mieux que l’édition retardée en 2021. Le témoin sans signal à 60,260 % sur 2020 est le même seuil exploratoire pression déjà observé, **pas un nouvel apport CFE**.

1 260 séances en entrée, chaque valeur libérée au premier minuit UTC après sa prochaine séance CFE datée. Cette règle prudente n’atteste pas les réceptions historiques, et le marqueur UTC des cibles ne vérifie que les fenêtres BTC. 366/365 mêmes origines, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Sources et garde d’édition](../20261216_world_cfe_vx_release_clock/REPORT.md).
