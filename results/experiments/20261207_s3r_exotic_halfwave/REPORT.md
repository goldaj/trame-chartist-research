# H1-218 HALFWAVE

Sur 43 800 origines BTC horaires (2017–21), la dissymétrie d'énergie prix/volume donne **55,669 %**, sous CUT (**55,714 %**) et sous le témoin en amplitude linéaire (**55,688 %**). Décaler les accents de volume d'une heure donne 55,650 %. Δ vs CUT −0,046 point, IC95 % apparié mensuel [−0,119 ; +0,032] ; borne unilatérale corrigée −0,127 point. 23 mois gagnants sur 59 ajustables et 298 décisions changées (0,68 % de la masse équilibrée), trop peu même si elles étaient toutes corrigées pour atteindre 60 % sur cette cohorte. Brier 0,245634 contre 0,245642 ; le témoin d'amplitude linéaire a le meilleur Brier brut (0,245631). Pas d'avantage de la forme quadratique établi.

La fixture isole le rôle de l'emplacement du volume ; l'agrégation n'isole pas le rôle de la répartition des transactions au sein de chaque heure. Les trois extensions ont quatre champs. Toutes les origines avaient l'historique exact requis, le premier mois reste à CUT faute de calibration antérieure sur cette archive. Fixtures : masque d'accent, énergie nulle, échelle, édition future, trou horaire, étiquettes futures hors calibration. Deux exécutions, métriques et archive privée identiques.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_218_HALFWAVE.md) · [Code](/research/s3r_exotic/halfwave_h1_218.py) · [Métriques](metrics.json). Réserves 2022–26 intactes ; résultat exploratoire sans trading.

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.halfwave_h1_218 --out exotic218
```
