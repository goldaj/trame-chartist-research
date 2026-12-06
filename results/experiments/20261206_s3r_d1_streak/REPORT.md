# D1-08 · STREAK

**53,60 % de précision équilibrée contre 53,72 % pour le témoin permuté**. Les épisodes horaires contigus n'ont pas d'avantage établi. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Additif (net et fréquences de signes) | 53,50 % | 0,248096 |
| STREAK | 53,60 % | 0,248100 |
| Frugal, net du dernier épisode | 53,72 % | 0,248103 |
| Témoin, 23 premières heures permutées | 53,72 % | 0,248086 |

STREAK – additif : +0,10 point, IC mensuel apparié 95 % −0,63 à +0,79 point (3/5 années). STREAK – témoin permuté : −0,12 point (−0,79 à +0,54; 1/5). STREAK – frugal : −0,11 point (−0,81 à +0,56; 2/5). Pas de progrès attribuable à l'ordre des séries et 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_08_STREAK.md) : `0af961a8af41a48ef0d3787eaafac453cc74a186`. Tests synthétiques : démarrage/arrêt des suites, place du zéro, permutation conservant le dernier rendement et les valeurs, invariance prix et futur. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.streak --data input --out daily08`. Aucun prix ou cas unitaire publié.

**Suite** : ne plus dépendre de l'ordre des heures. Tester si la concentration des amplitudes dans quelques gains ou quelques pertes renseigne au-delà du net, en comparant à des allocations d'amplitudes à polarité permutée qui conservent les masses positives et négatives.
