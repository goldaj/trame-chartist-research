# D1-157 RESIDUALNET

Apprendre les erreurs de TWIN avec un modèle plus large et plus longtemps entraîné donne **53,16 %** (64 unités, 240 mises à jour), contre **53,22 %** à 60 mises à jour et **54,52 %** pour TWIN. En petit, 8 unités : **53,45 %** à 60 mises à jour, **53,57 %** à 240. Le résidu linéaire donne **54,07 %**, meilleur que les quatre réseaux, mais sous TWIN. Pour le grand modèle long, Δ vs TWIN −1,363 point, IC95 % mensuel apparié [−3,183 ; +0,454] ; une année favorable sur quatre, Brier 0,248452 contre 0,247736. Il change 295 décisions (16,21 % de masse équilibrée), sans les corriger assez.

137 vs 1 089 paramètres par réseau, largeur 8 vs 64. Trois graines moyennées, quatre années ajustées et 2017 à TWIN. 720 mises à jour cumulées par configuration courte, 2 880 par configuration longue ; exécution complète de la matrice et des contrôles en 0,97 s écoulée (~0,96 s CPU cumulée), une mesure indicative sans comparaison matérielle. Ce pilote n'exclut pas d'autres architectures, données ou budgets. L'indice est que plus de capacité et de durée sur les mêmes entrées n'améliorent pas la direction ici.

1 826 clôtures 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures causalité et isolation des labels. Réserves 2022–26 intactes. [Protocole avant calcul](/research/s3r_d1/PROTOCOL_157_RESIDUALNET.md) · [Code](/research/s3r_d1/residualnet_d1_157.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.residualnet_d1_157 --out daily157
```
