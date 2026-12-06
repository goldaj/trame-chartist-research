# H1-96 · RIDGEFORM

**55,627 % contre 55,714 % pour CUT**. Ordonner les courbures des quatre blocs de quinze minutes ne procure pas d’avantage établi sur les mêmes données. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| RIDGEFORM | 55,627 % | 0,245644 |
| Blocs triés par amplitude | 55,660 % | 0,245640 |
| Phase permutée | 55,602 % | 0,245633 |
| Frugal, moyenne et bascules | 55,636 % | 0,245644 |

RIDGEFORM – CUT : −0,087 point, IC mensuel apparié 95 % −0,155 à −0,015 point (1/5 années). RIDGEFORM – trié : −0,033 point (−0,097 à +0,026; 2/5). RIDGEFORM – phase : +0,025 point (−0,076 à +0,134; 2/5). Le même multiensemble de courbures se comporte aussi bien ou légèrement mieux sans l'ordre exact dans ce protocole.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_96_RIDGEFORM.md) : `890a43b60dc766cd2b4bd3f179804f224b6139a1`. Tests synthétiques : rampe nulle en courbure, bosses signées, conjonction terminale et variation conservées dans les permutations, prix à échelle différente et prochain point invariants, lacune neutralisée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.ridgeform --manifest input-manifest.json --out exotic96`. Aucun prix ou cas unitaire publié.

**Suite** : ne plus modifier le pas des blocs pour chercher un score. Tester la concordance de la forme de l’heure terminée avec celle de l’heure précédente à information et retard appariés.
