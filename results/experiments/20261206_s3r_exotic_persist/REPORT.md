# Cycle 03 · PERSIST-AGE

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/1ed10d2a75522341cfbf6433245f31ca1ed0e1f4/research/s3r_exotic/PROTOCOL_03_PERSIST.md). Cohorte BTC H1 DR8 : 60 779 entraînement, 17 520 MONITOR 2020–21. Aucune cible 2022–26.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| ORBIT-4 | 54,28 % | 0,247525 |
| Centroïde énergie seul | 50,45 % | 0,249869 |
| ORBIT-4 + centroïde | 54,22 % | 0,247522 |
| Persistance amplitudes | 52,25 % | 0,249279 |
| Temps de fusion seuls | 52,25 % | 0,249595 |
| Amplitudes + temps | 52,81 % | 0,248980 |
| ORBIT + amplitudes + temps, primaire | 54,04 % | 0,247696 |
| ORBIT répété, contrôle 16 colonnes | 54,20 % | 0,247697 |

L’ajout de la date des renversements améliore la persistance seule de +0,55 point (IC apparié mensuel 95 % [0,14 ; 0,96]), mais le bras primaire perd 0,24 point par rapport aux quatre rangs seuls (IC [−0,55 ; +0,08]) et 0,16 contre le témoin répété (IC [−0,50 ; +0,18]). Aucune promotion. Le contrôle synthétique établit qu'on récupère une information chronologique, mais pas qu'elle prédise le prochain mouvement BTC. Cas bruts hors Git.

**Vérification.** Collision des amplitudes, séparation par dates, centroïdes exacts, plateaux et monotonie, mutation des observations postérieures. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions. Reproduction sur Python 3.12.16 / NumPy 2.3.5 avec le corpus H1 épinglé : `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.persist --out exotic03`. Voir [empreintes et intervalles](metrics.json).

**Suite.** Tester une grammaire de rythmes et d’événements (TROPICAL-VOL ou une version sur clôtures observées) avec comparaison appariée au temps physique, au signe du choc et ORBIT-4. Le comportement des dates ne justifie pas un modèle plus riche de persistance sur cet échantillon.
