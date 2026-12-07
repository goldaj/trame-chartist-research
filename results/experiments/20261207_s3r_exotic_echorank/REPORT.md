# H1-228 ECHORANK

**55,499 %** pour les rangs de rendement à heure UTC identique, sous **55,714 %** pour CUT ; rangs décalés de six heures **55,505 %**, rangs des heures immédiatement précédentes **55,574 %**. Δ vs CUT −0,215 point, IC95 % apparié mensuel [−0,362 ; −0,075] points, descriptif sur la cohorte exploratoire. 19 mois gagnants sur 59 ajustables et 931 décisions changées (2,13 % de masse équilibrée), trop peu même en les corrigeant toutes pour viser 60 %. Brier 0,245608 contre 0,245642 ; rang local plus bas (0,245599). Pas d'avantage de la phase exacte.

Les quatre rangs traitent les égalités comme un signe nul et utilisent sept références passées. La phase n'est pas ajustée. Pas d'imputation, même support complet de 43 800 origines 2017–21 ; premier mois à CUT faute de calibration. Fixtures rang, échelle, édition future, trou horaire, isolation des labels. Deux exécutions, métriques et archive privée identiques ; réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_228_ECHORANK.md) · [Code](/research/s3r_exotic/echorank_h1_228.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.echorank_h1_228 --out exotic228
```
