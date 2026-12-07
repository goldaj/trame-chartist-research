# H1-224 FOLDBACK

**55,687 %** pour les écarts d'un trajet à sa corde, sous **55,714 %** pour CUT ; témoin réordonné **55,699 %**, chemin cumulé brut **55,675 %**. Δ vs CUT −0,028 point, IC95 % apparié mensuel [−0,052 ; −0,005] points, descriptif sur la cohorte exploratoire. Brier 0,245641 contre 0,245642 ; le témoin cumulé brut a un Brier plus bas (0,245629) sans meilleur classement. 6 mois gagnants sur 59 ajustables et 26 décisions changées sur 43 800 origines, bien trop peu pour viser 60 % avec cette représentation.

Les aires sont calculées sur des fenêtres achevées avant le label, à partir de rendements normalisés, sans supposer de prix parcouru entre deux clôtures. Fixtures : même somme et histogramme, aires distinctes ; trajectoire droite, échelle, édition future, trou horaire, isolation des labels de calibration. Deux exécutions, métriques et archive privée identiques ; réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_224_FOLDBACK.md) · [Code](/research/s3r_exotic/foldback_h1_224.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.foldback_h1_224 --out exotic224
```
