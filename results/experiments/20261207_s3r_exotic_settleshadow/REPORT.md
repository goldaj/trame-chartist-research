# H1-223 SETTLESHADOW

**55,691 %** pour l'âge de la surprise de taux payé sur le perpétuel BTCUSDT, sous **55,714 %** pour CUT, **55,705 %** pour le témoin sans sensibilité à l'âge et **55,701 %** pour la phase décalée de quatre heures. Δ vs CUT −0,023 point, IC95 % apparié mensuel [−0,064 ; +0,021], 5 mois gagnants sur 22 ajustables. 78 changements sur 43 800 origines, soit 0,179 % de masse équilibrée ; trop peu même en les corrigeant tous pour les 60 %. Brier 0,245655 contre 0,245642 ; aucun apport établi.

17 461 origines ont le support exact, 16 080 après minimum de calibration. Le taux vient du dérivé Binance, la réponse officielle du spot Bitstamp ; l'heure nominale du règlement n'est ni une lecture d'estimation future, ni une preuve de l'heure d'accès public originelle. La marge de 2 h inclut la tolérance de 60 s de l'archive. Fixtures retard, zéro, trou, échelle, édition future et étiquettes. Deux exécutions, métriques et archive privée identiques ; réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_223_SETTLESHADOW.md) · [Code](/research/s3r_exotic/settleshadow_h1_223.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.settleshadow_h1_223 --private funding_sources --out exotic223
```
