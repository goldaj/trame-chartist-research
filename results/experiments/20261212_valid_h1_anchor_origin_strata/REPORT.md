# VALID : un écart de marque observable ne localise pas toutes les corrections
35 040 heures de la cohorte CUT 2018–21. Strates ordonnées par l'écart absolu entre la clôture à l'origine et la médiane des cinq clôtures M1 ; quantiles appris sur le passé avant chaque année, sans labels. Q20 = 0 dans les quatre plis, donc strate strictement sous Q20 vide (égalité affectée à la suivante). Aucune cible retirée.

| Strate causale | Heures | Signe final du groupe dépendant de la marque (a posteriori) | Contribution à l'avantage du plein (points BA) |
|---|---:|---:|---:|
| [Q20,Q40[ | 13 350 | 72 (0,54 %) | +0,415 |
| [Q40,Q60[ | 9 355 | 429 (4,59 %) | +0,268 |
| [Q60,Q80[ | 7 389 | 618 (8,36 %) | +0,550 |
| ≥ Q80 | 4 946 | 655 (13,24 %) | +0,369 |

Somme +1,602 points sur ce support (complet vs censuré). Le signe sensible à la marque augmente fortement avec l'écart observé, mais les **contributions à l'avantage existent dans toutes les strates** : seulement 23,05 % du delta dans la strate haute. Le groupe de 5,14 % où le signe bascule dans [l'autre diagnostic](../20261212_h1_anchor_path_sustained/REPORT.md) dépend du futur ; ne pas le confondre avec une porte à l'origine. Une donnée de cotation plus fine serait nécessaire pour distinguer des mécanismes, pas un balayage de seuils sur ce lot. Les quatre contributions sont descriptives et partagent le même historique ; NO fit, aucun changement de scores ni réserve ouverte.

Rejouer `OPENBLAS_NUM_THREADS=1 python /chemin/check.py` depuis le bac, mêmes dépendances M1 et empreintes que le diagnostic parent.
