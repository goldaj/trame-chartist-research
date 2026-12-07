# H1-231 SPECTRALCUT

**55,594 %** avec 16 projections non linéaires, **55,463 %** avec 128 ; **55,714 %** pour CUT. Le modèle large change 1 808 décisions contre 1 358 pour le compact, mais perd sur chacun des quatre plis ajustables contre CUT. Δ du large vs CUT −0,251 point, IC95 % apparié mensuel [−0,436 ; −0,074]. Les témoins linéaire et tanh à même largeur font 55,543 % et 55,488 % ; la base aléatoire n'apporte pas de gain établi. Brier large 0,245741 contre 0,245642 ; Brier compact 0,245634. Même 4,13 % de masse modifiée par le large est un peu trop faible pour 60 % dans le cas idéal où tous ses changements seraient justes.

33 coefficients ajustés en petit et 145 en grand, projections fixes de même graine et sans entraînement itératif ; le run complet apparié a pris environ 1,9 seconde écoulée sur un thread numérique (pas une mesure par modèle). 2017 reste à CUT faute de passé pour entraîner sur les prédictions de la référence. Résultat à capacité accrue mais pas un test de GPU, de modèle plus profond ni de passage à un nouveau corpus. Fixtures imbrication des projections, échelle, édition future et étiquettes. Deux exécutions, métriques et archive privée identiques ; réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_231_SPECTRALCUT.md) · [Code](/research/s3r_exotic/spectralcut_h1_231.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.spectralcut_h1_231 --out exotic231
```
