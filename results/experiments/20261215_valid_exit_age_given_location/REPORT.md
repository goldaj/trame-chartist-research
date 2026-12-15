# VALID : isoler l’âge du dernier franchissement de la position du prix

Une fois donné le prix relatif dans la plage, les bits de censure n'ajoutent pas d'information d'ordre. On leur donne néanmoins la même place dans toutes les variantes et on ajoute deux âges récents ou anciens. Assertion exacte de l'identité sur le corpus, puis mêmes règles, scores et journées que le [pilote précédent](../20261215_h1_backward_first_exit/REPORT.md), sans toucher à la réserve.

| BA | 2020 | 2021 |
|---|---:|---:|
| CUT local | 56,825 % | 53,813 % |
| Localisation + censure | 56,816 % | 53,489 % |
| + âges récents orientés | 56,704 % | 53,353 % |
| + âges anciens orientés | 56,449 % | 53,393 % |

L'âge récent améliore l'ancien de +0,254 point en 2020 (intervalle [0,010 ; 0,491]), mais le perd en 2021 (−0,040). Il reste derrière la localisation seule dans les deux fenêtres. Face à CUT : 89/100 puis 86/126 réparations/dégradations. L'oracle local avec réponses gagne **seulement 10 puis 1 corrections uniques** en ajoutant l'âge récent au menu CUT, localisation et âge ancien ; +0,114/+0,011 point de plafond. Pas de nouvelle grande famille à sélectionner ici.

Rejeu `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py <pilote-H1-âge/check.py> <pilote-H1-visibilité/check.py>`. [Protocole](PROTOCOL.md), [métriques](metrics.json).