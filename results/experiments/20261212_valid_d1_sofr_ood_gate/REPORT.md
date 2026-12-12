# VALID : le repli protège TWIN, mais désactive presque entièrement SOFR
366 cibles 2020, 352 admissibles avant garde géométrique. Médiane sans garde : 50,691 % ; IQR sans garde : 55,501 % ; TWIN : 56,652 %. Aucune retouche des correcteurs.

| Correcteur / contrôle | Poids TRAIN à l'intérieur | Jours 2020 admissibles après contrôle | Décisions changées vs TWIN |
|---|---:|---:|---:|
| Médiane / maximum par facteur | 91 % | 0/352 | 0 |
| Médiane / distance conjointe | 91 % | 0/352 | 0 |
| IQR / maximum par facteur | 93 % | 3/352 | 0 |
| IQR / distance conjointe | 90 % | 0/352 | 0 |

Les quatre bras protégés donnent exactement la BA TWIN 56,652 %. Le contrôle corrige donc la dégradation en refusant d'appliquer les résidus, pas en apprenant une nouvelle direction. Le plafond de quantile applique la même règle à tous les lots, avec égalités reflétées dans les poids acceptés. Ce résultat justifie de mesurer la **couverture restante** d'une protection et de distinguer retour sain au repère et amélioration. Ne pas élargir le seuil sur 2020. Aucune réserve utilisée, pas une confirmation : le minuscule support après contrôle est constaté sur un lot exploratoire déjà observé.

Rejeu `OPENBLAS_NUM_THREADS=1 python /chemin/check.py SOFR_2019.json SOFR_2020.json`, mêmes dépendances que [l'expérience parent](../20261212_d1_sofr_2020_frozen_transfer/REPORT.md).
