# D1-12 · STRATUM

**53,53 % de précision équilibrée**, au niveau de COMPASS-D1 et derrière les quatre mesures sans rang à 53,93 %. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| STRATUM, quatre rangs de séance | 53,53 % | 0,247872 |
| Témoin médiane | 53,78 % | 0,248088 |
| Quatre mesures, sans rang | 53,93 % | 0,248018 |
| Frugal, rangs de net et variation | 53,33 % | 0,247479 |

STRATUM – COMPASS : +0,009 point, IC mensuel apparié 95 % −1,84 à +1,98 points (3/5 années). STRATUM – médiane : −0,25 point (−1,54 à +1,03; 3/5). STRATUM – sans rang : −0,40 point (−1,96 à +1,20; 3/5). Le Brier frugal réduit l'erreur relative de 0,26 % face à COMPASS, mais la direction ne progresse pas. 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_12_STRATUM.md) : `d79457d4786b15941db1a89763323d61c3e74e4a`. Tests synthétiques : rang avec égalités, jour plat, historique invariant à une modification du jour courant, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.stratum --data input --out daily12`. Aucun prix ou cas unitaire publié.

**Suite** : passer du classement des séances à une mémoire des niveaux. Tester si plusieurs jours ont revisité des niveaux communs, versus des niveaux décalés de largeur comparable, en conservant toutes les cibles.
