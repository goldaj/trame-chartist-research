# D1-24 · CAPACITY : les réseaux plus grands ne justifient pas encore plus de calcul

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/a01c91f0568e21edb70da032981e725e913dd4e0/research/s3r_d1/PROTOCOL_24_CAPACITY.md), [scores complets](metrics.json), [outil](../../../research/s3r_d1/capacity.py). TWIN additif, cohorte inchangée de 1 826 clôtures cibles 2017–21 ; 45 ajustements CPU, trois graines, 135 checkpoints. Aucun autre corpus ni réserve.

| Largeur | Paramètres | 10 étapes | 40 étapes | 160 étapes | Temps cumulé* |
|---|---:|---:|---:|---:|---:|
| 8 | 201 | 52.01 % | 53.27 % | 54.06 % | 1.9 s |
| 32 | 1569 | 52.57 % | 53.76 % | 53.11 % | 3.1 s |
| 128 | 18561 | 53.06 % | 54.60 % | 52.61 % | 16.1 s |
| Ridge | — | — | — | 54,52 % (réf.) | — |

\* Temps mur des quinze fits de la largeur sur un thread CPU, incluant la lecture des checkpoints, mesuré sur le premier passage. Ce n'est pas un budget GPU.

Le meilleur checkpoint brut, **54,60 %** à 128 × 40, n'est qu'à **+0,08 point** de Ridge. À 160 étapes, le même réseau descend à **52,61 %** et dégrade le Brier de 0,24733 à 0,26594. Aucun des trois contrastes verrouillés ne conclut à une amélioration (taille −1,46 point, durée −0,45, contre Ridge −1,91). Les intervalles appariés restent compatibles avec de petits gains comme avec des pertes. La petite largeur continue d'augmenter de 10 à 160 étapes ; le plus gros réseau ne suit pas la même courbe. L'écart au score hors échantillon indique une dégradation de généralisation en fin d'entraînement pour cette configuration, pas une preuve que plus de puissance serait inutile avec d'autres entrées, une autre régularisation ou un autre horizon.

CPU, Torch 2.10.0+cpu, NumPy 2.3.5, données SHA-256 `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`. Fixtures d'encodage TWIN, inférence indépendante du reste du lot, répétabilité exacte sur deux campagnes hors chronométrage. Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.capacity --data input --out daily24`. Suite : répliquer sur H1 à grammaire CUT fixe tout en poursuivant la recherche de représentations. Aucun seuil atteint.
