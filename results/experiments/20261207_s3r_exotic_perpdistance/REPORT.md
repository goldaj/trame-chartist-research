# H1-230 PERPDISTANCE

**55,681 %** pour l'écart natif prix de marque–indice du dérivé Binance, sous **55,714 %** pour CUT ; variation de l'indice seul **55,724 %**, écart retardé **55,710 %**. Δ vs CUT −0,033 point, IC95 % apparié mensuel [−0,100 ; +0,024], 4 mois gagnants sur 10 ajustables. 106 directions changent (0,242 % de masse équilibrée), trop peu même en les corrigeant toutes pour atteindre 60 %. Brier 0,245658 contre 0,245642 ; pas de gain.

24 archives mensuelles vérifiées (600 512 octets compressés), 8 529 origines compatibles et 7 152 ajustables : sur ces seules heures, 53,88 % contre 54,07 %. Le prix de marque et l'indice sont en USDT sur le perpétuel, la cible sur le spot Bitstamp en USD. Le résultat ne mesure ni une possibilité d'exécution ni une base entre les deux devises. Tampon d'une heure après la clôture du fichier de bougie, l'archive ne prouve pas sa première disponibilité historique. [Archives publiques Binance](https://github.com/binance/binance-public-data/tree/master/python).

43 800 origines 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures base connue, rang, retard, trou, échelle et édition future. Réserves 2022–26 intactes. [Empreintes des fichiers](perpdistance-pins-2021.json) · [Collecteur](/research/s3r_exotic/perpdistance_source.py) · [Protocole avant calcul](/research/s3r_exotic/PROTOCOL_230_PERPDISTANCE.md) · [Code](/research/s3r_exotic/perpdistance_h1_230.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.perpdistance_h1_230 --private perpdistance_sources --pins results/experiments/20261207_s3r_exotic_perpdistance/perpdistance-pins-2021.json --out exotic230
```
