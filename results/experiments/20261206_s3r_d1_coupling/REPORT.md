# D1-15 · COUPLING

**53,18 % de précision équilibrée**, contre 53,33 % pour le socle prix et 53,52 % pour COMPASS-D1. La coïncidence horaire entre volume et prix ne produit pas de gain directionnel. Les 1 826 clôtures cibles 2017–21 ont toutes un volume horaire utilisable; mêmes cinq plis annuels, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| Prix seul | 53,33 % | 0,248113 |
| Marges prix-volume séparées | 53,28 % | 0,248143 |
| COUPLING | 53,18 % | 0,248135 |
| Frugal | 53,18 % | 0,248135 |
| Rotation volume 6 h | 53,34 % | 0,248143 |
| Permutation volume | 53,28 % | 0,248143 |

COUPLING – prix : −0,15 point, IC mensuel apparié 95 % −0,75 à +0,43 point (3/5 années). COUPLING – marges : −0,10 point (−0,32 à +0,12; 0/5). COUPLING – rotation : −0,16 point (−0,37 à 0,00; 0/5). La permutation conserve exactement les mêmes directions que les marges seules dans ce test. Aucun des contrastes ne satisfait le protocole. 70 % non atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_15_COUPLING.md) : `5fb91f85fd00bcbee7fa8e4ff65c4247674092fc`. Tests synthétiques : volume uniforme et volume invalide neutralisés, concentration connue, alignement, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.coupling --data input --out daily15`. Aucun prix ou cas unitaire publié.

**Suite** : passer du recouvrement à l'intérieur d'une séance à la variation conjointe de l'activité et de l'amplitude interséances, avec témoins de chaque variable séparément et un alignement causal décalé.
