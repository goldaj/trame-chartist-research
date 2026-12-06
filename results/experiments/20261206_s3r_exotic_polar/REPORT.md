# H1-84 · POLAR

**55,601 % de précision équilibrée contre 55,714 % pour CUT**. Orienter la géométrie des dernières heures par la tendance passée n’améliore pas la direction dans cet essai. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Forme brute et polarité additives | 55,565 % | 0,245550 |
| POLAR, six interactions | 55,601 % | 0,245532 |
| Témoin à polarité plus ancienne | 55,509 % | 0,245571 |
| Frugal, net 8 h orienté seul | 55,571 % | 0,245534 |

POLAR – CUT : −0,113 point, IC mensuel apparié 95 % −0,322 à +0,094 point (3/5 années). POLAR – additif : +0,036 point (−0,104 à +0,188; 2/5). POLAR – ancien : +0,092 point (−0,036 à +0,226; 3/5). Le Brier est plus bas de 0,045 % en relatif par rapport à CUT. Ce score descriptif ne prouve pas une amélioration directionnelle ni un effet indépendant.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_84_POLAR.md) : `f33bb609638f92684c5aa23c1112b3a561e2c2e5`. Tests synthétiques : bandes sans recouvrement, réflexion de la polarité et invariance conjointe, échelle et contrôle hérité de CUSHION pour le socle intraminute. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.polar --manifest input-manifest.json --out exotic84`. Aucun prix ou cas unitaire publié.

**Suite** : traiter les minutes sans changement de clôture comme un symbole distinct; tester si leur agencement (durée et dernier redémarrage) apporte quelque chose au-delà de leur proportion et de l’activité M1, sans enlever un seul cas.
