# D1-151 CPIWINDOW

**54,56 %** pour l'efficacité du parcours suivant une date CPI, **54,52 %** pour TWIN, **54,11 %** et **54,25 %** pour les témoins retardés de sept et quatorze jours. Écart vs TWIN +0,042 point, IC95 % apparié mensuel [−0,431 ; +0,555] points ; quatre années favorables sur cinq face à TWIN, trois face au témoin à deux semaines. 23 décisions changent (1,23 % de masse équilibrée), Brier 0,247891 contre 0,247736. Aucun gain établi.

Sur les 265 clôtures ajustables (300 éligibles dans chaque bras), 56,03 % contre 55,73 %, avec un Brier plus élevé. Contrairement à un signal très rare, le support théorique couvre 16,42 % de masse équilibrée, mais la règle n'en modifie qu'une petite fraction et ne pourrait pas atteindre 70 % même si toutes ses décisions modifiées étaient justes. Les dates BLS ne contiennent ni valeurs d'inflation ni consensus : 16 h UTC est une convention de lecture, pas une preuve de l'heure initiale. La comparaison concerne la trajectoire observée pendant la fenêtre, pas une anticipation de l'annonce.

1 826 clôtures 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures retard, expiration, trou, échelle et futur. Réserves 2022–26 intactes. [Dates BLS épinglées](../20261207_s3r_exotic_printtime/cpi-dates-2017-2021.json) · [Protocole avant calcul](/research/s3r_d1/PROTOCOL_151_CPIWINDOW.md) · [Code](/research/s3r_d1/cpiwindow_d1_151.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.cpiwindow_d1_151 --private results/experiments/20261207_s3r_exotic_printtime/cpi-dates-2017-2021.json --out daily151
```
