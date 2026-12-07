# D1-156 MARKTILT

**54,41 %** pour les écarts marque–indice combinés par demi-journée, sous **54,52 %** pour TWIN, au-dessus des contrôles indice seul (**54,16 %**) et séquence de prime tournée de 12 h (**54,15 %**). Δ vs TWIN −0,110 point, IC95 % apparié mensuel [−1,012 ; +0,824] points, trois mois favorables sur huit ajustables. 48 décisions changées (2,65 % de masse équilibrée), trop peu même toutes justes pour atteindre 70 %. Brier 0,247813 contre 0,247736, aucun apport établi.

Parmi 355 clôtures éligibles, 238 sont ajustables : 55,38 % contre 56,22 % pour TWIN sur ce support. Réemploi des 24 archives horaires 2021 épinglées ; ces heures portent sur le dérivé USDT et son indice, non sur la cotation cible Bitstamp USD. Pas de preuve de première mise à disposition de l'archive, marge d'une heure avant lecture du prix de marque. L'expérience ne simule pas de transaction ni de prix d'exécution.

1 826 clôtures 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures ordre, futur, échelle et trou. Réserves 2022–26 intactes. [Sources Binance épinglées](../20261207_s3r_exotic_perpdistance/perpdistance-pins-2021.json) · [Protocole avant calcul](/research/s3r_d1/PROTOCOL_156_MARKTILT.md) · [Code](/research/s3r_d1/marktilt_d1_156.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.marktilt_d1_156 --private perpdistance_sources --pins results/experiments/20261207_s3r_exotic_perpdistance/perpdistance-pins-2021.json --out daily156
```
