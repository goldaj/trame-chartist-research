# H1-95 · BIFURCATE

**55,681 % contre 55,714 % pour CUT**. Distinguer les hausses selon déplacement faible ou fort, puis recomposer leur probabilité, n’améliore pas la direction. Les 43 800 origines restent toutes évaluées; 23 085 (52,71 %) dépassent en amplitude leur médiane TRAIN. Cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT direct | 55,714 % | 0,245642 |
| BIFURCATE | 55,681 % | 0,245629 |
| Poids fixe | 55,685 % | 0,245635 |
| Apprentissage du poids permuté | 55,690 % | 0,245637 |

BIFURCATE – CUT : −0,033 point, IC mensuel apparié 95 % −0,081 à +0,016 point (3/5 années). BIFURCATE – poids fixe : −0,004 point (−0,042 à +0,038; 3/5). BIFURCATE – poids permuté : −0,009 point (−0,043 à +0,027; 2/5). Aucune supériorité attribuable à la séparation des tailles.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_95_BIFURCATE.md) : `dc5508b23e6cebce543407fbd6645470cf81dae6`. Tests synthétiques : composition de probabilités et bornes, conservation du nombre des cibles, médiane TRAIN et invariance aux labels futurs. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.bifurcate --manifest input-manifest.json --out exotic95`. Aucun prix ou cas unitaire publié.

**Suite** : ne pas ajouter de décodeurs d’amplitude. Revenir aux entrées et préinscrire une grammaire de concavité qui compare l’ordre des bosses à la même information sans ordre, en préservant les points terminaux et la variation totale.
