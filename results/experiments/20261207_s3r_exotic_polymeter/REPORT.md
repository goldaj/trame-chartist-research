# H1-220 POLYMETER

Sur 43 800 origines BTC horaires (2017–21), deux compteurs réinitialisés séparément par les accents de prix et de volume donnent **55,664 %**, sous CUT (**55,714 %**) et sous le témoin qui décale le temps fort de volume d'un cran (**55,718 %**, +0,004 point brut vs CUT ; pas de gain établi). Inversion des périodes à 55,643 %. Δ du candidat vs CUT −0,050 point, IC95 % apparié mensuel [−0,132 ; +0,031], 25 mois gagnants sur 59 ajustables et 473 décisions changées (1,08 % de masse équilibrée), trop peu même en les corrigeant toutes pour atteindre 60 % sur cette cohorte. Brier 0,245623 contre 0,245642 ; le témoin qui inverse les périodes donne un Brier brut inférieur (0,245612). L'association 3/5 correcte selon le protocole n'est pas étayée.

Le token recombine des rendements existants en quatre cases et conserve leur somme normalisée ; ce n'est pas une preuve de périodicité. Fixtures : horloges indépendantes, conservation de la masse signée, échelle, édition future, trou horaire, isolation des labels de calibration. Deux exécutions, métriques et archive privée identiques.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_220_POLYMETER.md) · [Code](/research/s3r_exotic/polymeter_h1_220.py) · [Métriques](metrics.json). Réserves 2022–26 intactes ; résultat exploratoire sans trading.

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.polymeter_h1_220 --out exotic220
```
