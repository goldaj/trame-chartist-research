# Cycle 17 · PHASE : énergie ou phase des longues fenêtres

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/90efa8bca609b5602f5863656120c34e5b6da6a9/research/s3r_exotic/PROTOCOL_17_PHASE.md). BTC/USD Bitstamp H1 ; 60 779 entraînement et 17 520 MONITOR. Toutes les origines sont gardées. Fenêtres 32/128 complètes : TRAIN 60779 / 60779, MONITOR 17520 / 17520.

| Bras | Direction équilibrée | Brier |
|---|---:|---:|
| Fréquence TRAIN | 50,00 % | 0,249874 |
| Ridge20 | 53,13 % | 0,249231 |
| Ancre 8 | 54,72 % | **0,247450** |
| Ancre + phase (primaire) | 54,09 % | 0,248085 |
| Ancre + énergie | 54,75 % | 0,247477 |
| Ancre + phases déplacées | 54,67 % | 0,247453 |

Primaire : −0,63 pp vs ancre (IC apparié mensuel [−1,03 ; −0,22]), −0,66 contre modules [−1,11 ; −0,21], −0,58 contre phases déplacées [−0,97 ; −0,16]. Décomposer le chemin par cette phase est nuisible dans l’évaluation ; l'énergie seule est au coude-à-coude avec l'ancre (écart ponctuel +0,025 pp, Brier légèrement moins bon). Rien à promouvoir.

Tests sur sinusoïde, translation et module préservé, lacune et futur. Deux exécutions identiques octet pour octet. `OPENBLAS_NUM_THREADS=1 python -m research.s3r_exotic.phase --out exotic17` sous Python 3.12.16 / NumPy 2.3.5. [Métriques et empreintes](metrics.json), cas bruts hors Git ; aucune cible post-2021 utilisée.

**Suite** : l’heure UTC a mieux résisté que les autres enrichissements. Tester la forme *relative à sa même heure les jours précédents* avec témoin de décalage calendaire, plutôt que rééchantillonner une nouvelle forme équivalente.
