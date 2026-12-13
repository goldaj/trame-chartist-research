# VALID — Classer sur la direction change vraiment le choix H+1

Sur les 16 756 prévisions internes de 2013–14 (20 h d'embargo), la précision équilibrée désigne **rangs**, la log-loss désigne **corps/mèches typés**. Trois des six comparaisons par paires de lecteurs sont en sens opposé selon la métrique. Les classements pour chacune des deux métriques se retrouvent à l’identique sur les 17 544 heures suivantes de 2015–16, avec les mêmes décodeurs mensuels et le même seuil par mois.

| Choix fait sur 2013–14 | Précision équilibrée 2015–16 | Log-loss 2015–16 |
|---|---:|---:|
| Rangs, selon la direction | **55,418 %** | 0,693314 |
| Corps/mèches, selon la log-loss | 50,659 % | **0,692647** |

Écart directionnel **+4,759 points**, IC apparié mensuel [ +2,254 ; +6,607 ], positif en 2015 (+3,211 points) et en 2016 (+6,307). Contrairement au [premier essai de portefeuille](../20261208_s3r_exotic_portfoliobudget/REPORT.md), ici on ne modifie pas le décodeur : cela isole l’importance pratique du classement. Cela ne fait pas du meilleur des quatre le nouveau CUT : le panel est interne et ancien et ne compare pas le repère sur les mêmes dates.

[Protocole](PROTOCOL.md) · `OPENBLAS_NUM_THREADS=1 python run.py` après génération de l’OOF privé. Ni ajustement nouveau, ni réévaluation 2017–21, ni réserve ouverte.