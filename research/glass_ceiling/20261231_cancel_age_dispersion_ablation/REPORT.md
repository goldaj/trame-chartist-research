# Dispersion contre moyenne des mêmes appariements · ablation J+1

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/fa37bcefe89ef284103f73c068f28248a80dae15) ; [pilote parent](../../../results/experiments/20261231_d1_cancel_age_dispersion/REPORT.md). Les 48 sorties agrégées du parent sont exactement reproduites (pas seulement la BA) ; deux replays identiques 2,529/2,599 s, fixtures et préfixes inchangés. Aucun nouveau modèle ni réserve ouverte. Comparaison variance moins moyenne, mêmes origines et disciplines.

| TEST | Discipline | ΔBA pp | Borne pp | R/D | R0/D0 | R1/D1 | Support commun | Oracle union % |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | LIFO | -5.524 | -8.911 | 56/80 | 55/3 | 1/77 | 355/365 | 70.235 |
| 2015 | FIFO | -1.524 | -7.394 | 104/106 | 17/77 | 87/29 | 354/365 | 75.920 |
| 2016 | LIFO | -2.097 | -6.198 | 52/75 | 44/3 | 8/72 | 362/366 | 65.760 |
| 2016 | FIFO | 0.284 | -3.162 | 81/67 | 14/51 | 67/16 | 360/366 | 70.604 |
| 2017 | LIFO | 0.799 | -1.099 | 21/18 | 6/5 | 15/13 | 359/365 | 57.982 |
| 2017 | FIFO | 1.389 | -3.943 | 128/94 | 15/75 | 113/19 | 360/365 | 82.459 |
| 2018 | LIFO | -2.999 | -5.913 | 16/27 | 8/15 | 8/12 | 360/365 | 58.698 |
| 2018 | FIFO | -3.026 | -10.547 | 112/124 | 43/74 | 69/50 | 365/365 | 82.312 |
| 2019 | LIFO | -1.363 | -4.383 | 27/32 | 9/11 | 18/21 | 359/365 | 59.901 |
| 2019 | FIFO | 0.948 | -6.964 | 123/119 | 56/63 | 67/56 | 365/365 | 84.644 |
| 2020–21 | LIFO | 0.175 | -1.622 | 52/51 | 26/24 | 26/27 | 727/731 | 57.162 |
| 2020–21 | FIFO | -1.686 | -6.172 | 244/234 | 42/162 | 202/72 | 731/731 | 84.158 |

**0/12** bornes positives malgré cinq gains de point et 2 043 désaccords cumulés. En 2020–21, LIFO +0,175 pp, borne −1,622, 103 bascules. FIFO −1,686 pp malgré 244 réparations contre234 dommages, car 42R/162D non-hausses et 202R/72D hausses ; BA pondère les deux classes. Oracle FIFO 84,158 % dans cette fenêtre, support commun731/731 : un choix connaissant la réponse exploiterait la diversité, mais les têtes réelles restent 50,789/52,475 %, sous LAST57,362. Au total huit oracles d'union sur douze dépassent60 %, aucune différence de variance réelle ne gagne avec borne positive. Ceci ferme la question appariée de ce pilote, non toute famille mathématique d'annulation. Ne pas traiter le plafond rétrospectif comme une stratégie ; pas de promotion ni ajout de simulation au compteur.
