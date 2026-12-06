# D1-14 · BEACON

**53,25 % de précision équilibrée**, contre 53,52 % pour COMPASS-D1 et 53,32 % pour le repère immobile. Projeter la zone des journées précédentes ne produit pas de gain établi. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| BEACON | 53,25 % | 0,248330 |
| Témoin horizon fixe | 53,32 % | 0,248242 |
| Témoin de pente retardée | 52,06 % | 0,248273 |
| Frugal, résidu terminal | 52,95 % | 0,248278 |

BEACON – COMPASS : −0,27 point, IC mensuel apparié 95 % −1,49 à +1,03 point (1/5 années). BEACON – immobile : −0,07 point (−1,31 à +1,16; 2/5). BEACON – retardé : +1,19 point (−0,63 à +2,99; 4/5). Le taux inférieur à COMPASS et l’incertitude face au témoin retardé empêchent toute attribution. 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_14_BEACON.md) : `5e6280d902895d1f7566d2c55385f9e571539fce`. Tests synthétiques : disparition du résidu pour la rampe connue, réentrée constatée, centre indépendant du jour courant, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.beacon --data input --out daily14`. Aucun prix ou cas unitaire publié.

**Suite** : abandonner la projection de zones pour le prochain essai; comparer une représentation de la concentration conjointe de volume et de variation à une représentation du prix seul, si les volumes historiques sont complets. Sinon tester sur la cohorte inchangée avec reconnaissance explicite d’absence de volume.
