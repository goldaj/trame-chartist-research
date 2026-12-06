# D1-13 · SHELF

**53,87 % de précision équilibrée**, contre 53,52 % pour COMPASS-D1 et 54,39 % pour le témoin décalé. Les visites des vrais niveaux n'ont pas d'avantage établi. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| SHELF | 53,87 % | 0,248317 |
| Distance seule | 53,60 % | 0,248137 |
| Frugal, distance et fréquence | 53,31 % | 0,248162 |
| Niveaux décalés vers le haut | 54,39 % | 0,247940 |

SHELF – COMPASS : +0,35 point, IC mensuel apparié 95 % −1,23 à +1,97 point (4/5 années). SHELF – distance : +0,27 point (−0,94 à +1,50; 5/5). SHELF – témoin décalé : −0,53 point (−1,99 à +0,95; 2/5). Les trois bornes corrigées sont négatives. Le chiffre de 54,39 % vient d'un témoin et ne démontre ni supériorité ni 70 %.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_13_SHELF.md) : `2917bc363d6c080a4062b3c1a198b23a3e58f223`. Tests synthétiques : comptage d'une visite par jour, mesure de distance, échelle et futur invariants. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.shelf --data input --out daily13`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas optimiser le décalage d'un témoin gagnant. Identifier ce qui différencie la stabilité relative du repère d'une simple pente passée par un contrôle neutre et des trajectoires synthétiques connues, puis comparer sur les mêmes jours.
