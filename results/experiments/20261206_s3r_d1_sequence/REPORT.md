# D1-34 · SEQUENCE : huit jours ordonnés ne battent pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/f92e8f89b80190ee42adef8cbbbe8fee211ecdcf/research/s3r_d1/PROTOCOL_34_SEQUENCE.md), [scores et courbes internes](metrics.json), [chronométrage](timing.json), [outil](../../../research/s3r_d1/sequence.py). 1 826 clôtures cibles 2017–21 ; même objectif journalier ; validation interne avec embargo de 28 jours et checkpoints décidés avant le SCORE.

| Bras | Paramètres réseau | Précision équilibrée | Brier | Temps cumulé* |
|---|---:|---:|---:|---:|
| conv | 753 | 50.3451 % | 0.2501616 | 1.8 s |
| flat | 489 | 51.4353 % | 0.2489117 | 0.9 s |
| ridge | — | 54.5206 % | 0.2477358 | — |
| ridgeflat | — | 52.5802 % | 0.2496963 | — |
| rotation | 753 | 50.7362 % | 0.2498200 | 1.8 s |
| terminal | 273 | 50.9214 % | 0.2487468 | 0.8 s |

\* Temps mur des dix fits de chaque réseau à un thread CPU, premier passage, hors construction des tokens. Le conv et le témoin de rotation ont le même nombre de paramètres.

La convolution ordonnée produit **50,35 %** contre **50,74 %** pour les sept tokens antérieurs permutés (−0,39 point ; IC apparié mensuel 95 % −2,40 à +1,52 point), **51,44 %** pour le MLP aplati et **50,92 %** pour le MLP terminal. TWIN Ridge reste à **54,52 %**, exploiter les huit tokens par Ridge aplati fait 52,58 %. Aucun contraste ne passe ; aucune année gagnée par le conv contre TWIN. La validation interne choisit les checkpoints 16/64/192 respectivement 4/4/2 fois sur dix. Ce résultat porte sur les entrées TWIN et ce petit mécanisme ; il ne teste pas une architecture tri-hybride complète.

CPU Torch 2.10.0+cpu, NumPy 2.3.5, empreinte H1 et résultats annuels. Contrôles de continuité, causalité, conservation du terminal sous rotation et sélection indépendante des cibles SCORE. Une unité horaire résiduelle dans la première fixture a été corrigée avant toute lecture de la série. Deux exécutions complètes ont donné les mêmes métriques et sorties privées. Rejouer MIRRORDAY-33 pour la sortie témoin, puis `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.sequence --data input --out daily34`. Aucune réserve ni valeur par cas publiée.
