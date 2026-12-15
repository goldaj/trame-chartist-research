# H1 · Le ratio argent/or ne relève pas CUT

Deux lots de **8 759 heures**, avec **253 et 252 séances source distinctes**, respectivement. Le rapport compare la valeur liquidative SLV à la clôture échangée GLD : pas deux cours cotés à la même seconde. Une séance source commune n'est utilisée qu'à partir d’un retard de deux jours calendaires UTC. Troncature vérifiée.

|  | 2020 | 2021 |
| --- | ---: | ---: |
| CUT | 56,825 % | 53,813 % |
| Argent seul | 56,674 % | 53,458 % |
| Or seul | 56,808 % | 53,540 % |
| Les deux séparément | 56,553 % | 53,492 % |
| Rapport argent/or | 56,618 % | 53,413 % |
| Rapport reculé d’une séance | 56,517 % | 53,435 % |

Le rapport corrige **123 et 73** décisions CUT, et en dégrade **142 et 108**. Face à l’or seul, l’écart a pour IC95 [−0,521 ; +0,164] et [−0,391 ; +0,131] point. Face à CUT : [−0,591 ; +0,174] puis [−0,757 ; −0,070]. Aucune amélioration directionnelle ni preuve qu’un raccourcissement du délai serait sûr.

[Archive argent et limites](../20261215_world_slv_nav_qualification/REPORT.md). Rejouer depuis le checkout TRAME avec `PYTHONPATH=. python check.py <squelette H1> <lecteur SLV NAV> <archive sponsor épinglée> <calendrier GLD épinglé>`. Aucune réserve ni données individuelles.