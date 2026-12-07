# D1-153 CPISTATE

L'accélération CPI couplée à la direction et à l'amplitude BTC donne **54,39 %**, sous **54,52 %** pour TWIN, au-dessus du chiffre brut (**53,80 %**) et de l'accélération du mois précédent (**53,24 %**). Δ vs TWIN −0,127 point, IC95 % mensuel apparié [−0,967 ; +0,656], deux années gagnantes sur cinq ; le contrôle de l'accélération du mois précédent est dépassé sur les cinq années mais reste sous la référence. Brier 0,247961 contre 0,247736. Aucun gain directionnel global établi.

La fenêtre de 28 jours rend 1 230 clôtures éligibles (67,48 % de masse équilibrée), 1 103 ajustables ; seules 46 décisions changent (2,52 % de masse équilibrée), trop peu même toutes justes pour atteindre 70 %. Sur le support ajusté, 54,02 % contre 54,22 % pour TWIN. La couverture n'est pas le nombre de points modifiés : les états CPI sont seulement 44 marqueurs, avec dates, fuseaux et délai hérités de H1-226, sans consensus ni série révisée.

1 826 clôtures 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures retard, expiration, trou, échelle et futur. Réserves 2022–26 intactes. [Chiffres BLS et horodatages épinglés](../20261207_s3r_exotic_cpiletter/cpi-headline-2017-2021.json) · [Protocole avant calcul](/research/s3r_d1/PROTOCOL_153_CPISTATE.md) · [Code](/research/s3r_d1/cpistate_d1_153.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.cpistate_d1_153 --private results/experiments/20261207_s3r_exotic_cpiletter/cpi-headline-2017-2021.json --out daily153
```
