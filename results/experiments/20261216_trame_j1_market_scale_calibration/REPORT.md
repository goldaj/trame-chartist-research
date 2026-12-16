# BTC J+1 — Le recalibrage du token ne se transfère pas non plus au journalier

**56,317 % pour TWIN** sur les 731 origines 2020–2021. Avec le recalibrage causal, **55,140 %** en additif ou **54,889 %** avec interaction. Le seuil fixe dégrade moins TWIN mais ne le dépasse pas. Le témoin à médiane retardée fait mieux que la médiane causale en additif, malgré davantage de décisions changées. Aucun gain de direction confirmé.

| Représentation | 2020 | 2021 | Total | Corrections / erreurs ajoutées |
|---|---:|---:|---:|---:|
| TWIN | 56,652 % | 55,698 % | 56,317 % | 0 / 0 |
| Ordre seul | 56,652 % | 55,430 % | 56,191 % | 0 / 1 |
| Seuil fixe, additif | 56,415 % | 55,698 % | 56,191 % | 1 / 2 |
| Seuil fixe, interaction | 56,415 % | 55,698 % | 56,191 % | 1 / 2 |
| Médiane causale, additif | 55,599 % | 54,320 % | 55,140 % | 14 / 22 |
| Médiane causale, interaction | 54,479 % | 54,882 % | 54,889 % | 11 / 21 |
| Médiane retardée, additif | 55,599 % | 55,122 % | 55,517 % | 20 / 25 |
| Médiane retardée, interaction | 54,006 % | 54,601 % | 54,488 % | 13 / 26 |

**Transfert de protocole, pas de réoptimisation.** Même recette, pénalité et coefficient que [H+1](../20261216_trame_h1_market_scale_calibration/REPORT.md), transposée à l’échelle UTC jour : clôtures minute sur 1 441 points déjà connus, étendue logarithmique et ordre des extrema ; médiane des 64 journées précédentes avec au moins 48 données, témoin de retard de 7 jours. Décision `score>prior`, comme TWIN, au seuil existant. 1 037 origines TRAIN éligibles avant 2020 et 731 MONITOR éligibles. Les sources 2017–2021 et la référence TWIN ont des hashes vérifiés ; 2022–2026 demeure fermé. Le 54,521 % historique TWIN sur cinq ans n'est pas le comparateur du tableau : ici le sous-panel commun est 2020–2021.

Le modèle causal ne se trompe pas seulement d'échelle : plus de modifications n'implique pas plus de corrections, et aucune variante ne supplante TWIN ni en 2020 ni en 2021. Les scores ne disent rien de la prévision d'amplitude ni de la rentabilité. Ne pas ajuster davantage ce seuil sur les mêmes deux années.

Reproduire : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 run.py <racine-des-caches-pre2022>`. Rejeu identique octet pour octet, SHA-256 agrégat `165eac3f7a701ffa573fca6aee9db49eef9998d859520ea8d6dd9be4d66412eb`. Aucun prix ou cas individuel publié.
