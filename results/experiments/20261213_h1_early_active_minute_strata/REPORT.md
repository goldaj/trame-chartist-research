# H+1 — le bon score ancien n’est pas uniforme selon le nombre de minutes échangées

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Repère OOF avant 2017](../20261213_h1_cut_pre2017_oof/REPORT.md)

**25 391 origines**, grille M1 et empreintes vérifiées. Une bougie est « active » uniquement si son volume est positif dans la dernière heure close. Les deux modèles sont comparés sur les mêmes cibles et dates, avec leurs seuils natifs.

| Minutes actives sur 60 | Heures | CUT | RANGS | Cible H+1 plate |
|---|---:|---:|---:|---:|
| 0–10 | 56 | 65,625 % | 61,979 % | 5,36 % |
| 11–30 | 4 088 | 59,963 % | 57,693 % | 2,23 % |
| 31–50 | 13 956 | 57,788 % | 55,391 % | 0,99 % |
| 51–60 | 7 291 | 55,710 % | 54,728 % | 0,53 % |

Les 56 heures de la première strate ne sont pas un score validé ni une percée. La meilleure performance ancienne se concentre sur le marché peu actif ; ces strates n'ont pas la même composition (les heures à 51–60 minutes actives représentent environ **35,68 %** des heures de 2014 mais **20,56 %** en 2016). Cela suggère de contrôler l'activité et les prix plats avant de discuter un transfert temporel, pas d'exploiter un seuil optimisé. Les écarts ne prouvent pas que l'activité cause la différence, ni que les scores des époques soient interchangeables. Aucun fit ; deux replays exacts. Aucun calcul de marché après 2016, aucune réserve.