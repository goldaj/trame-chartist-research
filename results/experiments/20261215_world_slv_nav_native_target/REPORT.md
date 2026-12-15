# WORLD · L’argent n’améliore pas la réplication de la grammaire adaptative

Même calendrier pour les deux cibles, **253 séances en 2020 et 252 en 2021**. SLV désigne sa valeur liquidative, GLD sa part échangée ; comparer les scores ne rend pas les cibles identiques. Les trois égalités SLV de 2020 sont des non-hausses selon la cible stricte. [Provenance du NAV](../20261215_world_slv_nav_qualification/REPORT.md).

| Cible, année | TRAIN long : simple / adaptatif / grille | TRAIN récent : simple / adaptatif / grille |
| --- | ---: | ---: |
| SLV NAV, 2020 | 50,270 / 50,408 / 48,962 % | 49,109 / 50,928 / 49,715 % |
| SLV NAV, 2021 | 50,804 / 51,696 / 53,125 % | 48,661 / 48,661 / 46,786 % |
| GLD clôture, 2020 | 47,570 / 53,785 / 52,633 % | 46,122 / 47,338 / 47,428 % |
| GLD clôture, 2021 | 50,006 / 48,501 / 48,882 % | 50,831 / 51,757 / 49,726 % |

Sur SLV, l’adaptatif ne se distingue pas de façon robuste du modèle simple : avec TRAIN long, IC95 appariés [−2,133 ; +2,368] et [−2,159 ; +3,785] points. La grille de SLV profite ponctuellement de l’historique long en 2021 (53,125 contre 46,786), mais ne dépasse pas avec certitude le modèle simple long (IC [−0,097 ; +5,093]). Sur GLD en 2020, l’adaptatif long bat sa base (+6,215 points, IC [+0,673 ; +11,761]) mais pas de réplication en 2021 (−1,505 point) et pas de distinction établie face à la grille en 2020. Les tailles des TRAIN sont de 3 157 contre 1 207 observations en 2020, et 3 410 contre 1 460 en 2021 ; durée et régimes historiques varient ensemble.

Rejouer au checkout avec `python check.py <lecteur SLV épinglé> <pilote VIX épinglé> <archive iShares épinglée> <cache GLD épinglé>` sur un fil CPU. Ni scores BTC ni règle négociable ; aucune réserve ni série brute publiée.