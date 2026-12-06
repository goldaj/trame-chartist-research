# Cycle 26 · RIFT-CHECK : comparaison annuelle à chronologie fixée

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/c5af70c1f944bfb2f37ec0d54604a1b48dbc8053/research/s3r_exotic/PROTOCOL_26_RIFTCHECK.md). Cinq plis annuels 2017–21, **43 800 origines** H1 déjà étudiées, embargo de 20 h. M1 montré exclusivement à l'intérieur de la dernière bougie H1 close. Raccord de toutes les heures des cinq plis. Octets identiques pour les cibles et toutes les prédictions historiques ORBIT-4 et ORBIT + heure des mêmes plis.

| Année | Ancre ORBIT + heure UTC | RIFT terminal (primaire) | RIFT avec blocs triés |
|---|---:|---:|---:|
| 2017 | 53.46 % | 53.55 % | 53.82 % |
| 2018 | 56.66 % | 56.81 % | 57.27 % |
| 2019 | 55.60 % | 56.70 % | 56.25 % |
| 2020 | 56.00 % | 56.60 % | 56.06 % |
| 2021 | 53.63 % | 53.82 % | 54.35 % |
| Regroupé | 55,01 % | 55,43 % | **55,50 %** |

Le bras **primaire** gagne 0,42 pp contre l'ancre, mais son IC apparié mensuel [−0,04 ; +0,85] traverse zéro : le critère de stabilité primaire n’est pas franchi malgré cinq deltas positifs. Le **témoin** trié gagne 0,49 pp (IC [0,16 ; 0,82] pp) avec cinq deltas positifs également. Primaire vs trié : −0,07 pp, IC [−0,48 ; +0,33]. Ce résultat indique que l'activité relative des deux blocs mérite un contrôle, sans créditer l'ordre des blocs ou transformer cette comparaison rétrospective en preuve indépendante. Aucun 60 % atteint ou validé.

Deux exécutions identiques octet pour octet et parité des cas et repères du cycle CALENDAR. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.rift_check --out exotic26` sous Python 3.12.16 / NumPy 2.3.5 avec les archives épinglées. [Métriques et empreintes](metrics.json), données par cas hors Git, aucun jeu réservé ouvert.

**Suite** : l’ordre n’expliquant pas le gain, prioriser un token directement symétrique en ordre des deux segments et une décomposition de l'activité abs/signée. Les futurs essais ne doivent pas sélectionner la fenêtre en comparant plusieurs fois les scores sur MONITOR.
