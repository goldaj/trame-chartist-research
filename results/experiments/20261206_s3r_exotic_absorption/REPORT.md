# H1-86 · ABSORPTION

**55,656 % contre 55,714 % pour CUT**. Distinguer une minute plate active d’une minute plate sans volume ne donne pas un meilleur score directionnel. Même 43 800 origines, cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT | 55,714 % | 0,245642 |
| Socle activité | 55,619 % | 0,245676 |
| ABSORPTION | 55,656 % | 0,245665 |
| Frugal, fraction de volume plat 59 min | 55,627 % | 0,245674 |
| Rotation des volumes | 55,681 % | 0,245697 |
| Permutation des volumes | 55,652 % | 0,245700 |

ABSORPTION – CUT : −0,058 point, IC mensuel apparié 95 % −0,190 à +0,073 point (2/5 années). ABSORPTION – activité : +0,037 point (−0,069 à +0,143; 3/5). ABSORPTION – rotation : −0,025 point (−0,104 à +0,049; 1/5). Nombre d'années et bornes corrigées ne valident pas l’hypothèse.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_86_ABSORPTION.md) : `486a3a459c680ac2c7af7ff6daca1e7b4dcddcdc`. Tests synthétiques : rotation change le recouvrement à mêmes fréquences et volumes, volume nul, échelle et futur invariants, lacune neutralisée. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.absorption --manifest input-manifest.json --out exotic86`.

**Suite** : tester une grammaire de rareté sur les prix et les volumes conjointement sans mesurer leurs seuls recouvrements instantanés, via une transition d'état d'activité de l'heure précédente à l'heure courante. Sur les récents essais, aucun score ne justifie d'ouvrir la réserve.
