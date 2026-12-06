# D1-11 · SHOCK-D1

**53,23 % de précision équilibrée contre 53,52 % pour COMPASS-D1**. Découper le jour autour du plus grand mouvement horaire ne produit pas de gain. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| SHOCK-D1 | 53,23 % | 0,248175 |
| Frugal, choc signé et récupération | 53,49 % | 0,248027 |
| Pivot à la 12e heure | 53,46 % | 0,248176 |
| 21 premières heures permutées | 53,44 % | 0,247850 |

SHOCK – COMPASS : −0,29 point, IC mensuel apparié 95 % −1,60 à +1,07 point (2/5 années). SHOCK – pivot milieu : −0,23 point (−1,65 à +1,20; 2/5). SHOCK – permutation : −0,21 point (−1,86 à +1,52; 2/5). Aucun des critères d'attribution ne passe et 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_11_SHOCK_D1.md) : `4b24502d5ad6fafacb51de0115f761e5119d4765`. Tests synthétiques : pivot choisi au dernier ex æquo, récupération signée, somme reconstituée, journée plate, échelle/futur. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.shock_d1 --data input --out daily11`. Aucun prix ou cas unitaire publié.

**Suite** : passer du choc unique à la position du jour dans une distribution causale de variations relatives sur les jours précédents. Distinguer une information de rang de l’effet d’un régime de volatilité persistant.
