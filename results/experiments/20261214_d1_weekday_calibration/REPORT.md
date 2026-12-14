# J+1 : le recalage hebdomadaire de TWIN améliore parfois Brier, pas le sens

| TRAIN → lot | Cas | TWIN | Jour de semaine | Même table décalée de deux jours | Correction constante |
|---|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 366 | 56,696 % | 56,046 % | 53,421 % | 56,196 % |
| 2017–19 → 2021 | 364 | 55,838 % | 53,676 % | 55,032 % | 54,017 % |
| 2020 → 2021 | 364 | 55,838 % | 52,519 % | 54,938 % | 49,873 % |

En 2021, TRAIN long, la phase est moins bonne même que la correction décalée. Elle corrige 26 erreurs et en crée 34 ; Brier baisse pourtant de 0,249992 à 0,249662. Elle ne s’améliore pas avec un entraînement plus récent ; les bornes basses par blocs mensuels sont négatives. Pas de généralisation de ces résultats aux données externes ou à d'autres saisons. Rejouer `python check.py <sorties gelées TWIN>` (SHA inclus, 4 096 tirages seed 42). Pas de réserve ni modification de TWIN.