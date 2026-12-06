# D1-05 · THRESHOLD

**53,36 %** de précision équilibrée contre 53,52 % pour COMPASS-D1. Les entrées et sorties de la plage de la veille ne font pas mieux que la position finale seule. Même 1 826 clôtures cibles, cinq plis annuels 2017–21, sans cibles de 2022–26.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,00 % | 0,248829 |
| Quatre rangs D1 | 52,29 % | 0,247931 |
| COMPASS-D1 | 53,52 % | 0,248117 |
| THRESHOLD, cinq champs | 53,36 % | 0,248142 |
| Frugal, position terminale | 53,42 % | 0,248133 |
| Même largeur autour de la médiane | 53,03 % | 0,248258 |
| États des 23 premières heures permutés | 53,21 % | 0,248164 |

THRESHOLD – frugal : −0,06 point, IC mensuel apparié 95 % −0,74 à +0,60 point, 4/5 années gagnantes. THRESHOLD – ordre permuté : +0,15 point (−0,21 à +0,54 ; 3/5). THRESHOLD – médiane : +0,33 point (−0,49 à +1,21 ; 2/5). Aucun des contrastes ne satisfait le critère préinscrit. Aucun 70 % atteint.

[Protocole avant exécution](../../../research/s3r_d1/PROTOCOL_05_THRESHOLD.md) : `0f4760d9c8192de341fc8c5d9636dad76efe9854`. Tests synthétiques : franchissements et frontières incluses, occupation inchangée dans le témoin d’ordre, invariance prix/futur, lacune héritée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.threshold --data input --out daily05`. Aucun prix ou cas unitaire publié.

**Suite** : discrétiser le jour sur une horloge définie par la variation absolue déjà réalisée, puis tester si son alternance (vs quantité d'activité) apporte un signal au-delà du découpage régulier.
