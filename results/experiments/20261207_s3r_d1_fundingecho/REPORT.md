# D1-159 FUNDINGECHO

**54,58 %** pour les variations de financement réglé et de prime native du dérivé, **54,52 %** pour TWIN, **53,88 %** pour indice seul et **54,16 %** pour le financement tourné. Δ vs TWIN +0,059 point, IC95 % apparié mensuel [−0,483 ; +0,686], trois mois favorables sur huit. 29 décisions changent (1,57 % de masse équilibrée), trop peu même toutes justes pour atteindre 70 %. Brier 0,247519 contre 0,247736 (écart descriptif −0,088 %). Aucun gain établi.

352 origines éligibles, 236 ajustées : 57,08 % contre 56,67 % sur ce support. Les taux sont déjà réglés et le prix de marque apparié à l'indice à la même heure nominale, pas au prochain taux estimé. Une marge de deux heures est imposée. L'indice et le dérivé Binance sont en USDT ; la cible est BTC/USD spot Bitstamp. La prime n'est pas considérée négociable.

1 826 clôtures 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures différence de signe, retard, trou et futur. Réserves 2022–26 intactes. [Sources marque–indice épinglées](../20261207_s3r_exotic_perpdistance/perpdistance-pins-2021.json) · [Protocole avant calcul](/research/s3r_d1/PROTOCOL_159_FUNDINGECHO.md) · [Code](/research/s3r_d1/fundingecho_d1_159.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.fundingecho_d1_159 --private perpdistance_sources --pins results/experiments/20261207_s3r_exotic_perpdistance/perpdistance-pins-2021.json --funding funding_sources --out daily159
```
