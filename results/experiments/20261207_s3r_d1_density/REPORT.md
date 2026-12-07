# D1-146 DENSITY

**53,66 %** pour les frais moyens par transaction concentrés les jours de blocs denses, sous **54,52 %** pour TWIN, **53,87 %** pour le masque tourné et au-dessus des **53,43 %** pour le nombre de transactions sans normaliser par blocs. Δ vs TWIN −0,856 point, IC95 % mensuel apparié [−1,843 ; −0,044] points, descriptif sur la cohorte exploratoire. Brier 0,247781 contre 0,247736. 57 décisions changées (3,06 % de masse équilibrée), 9 mois gagnants sur 56 ajustables. C'est insuffisant pour les 70 % même si ces changements étaient tous corrects.

Les 1 826 clôtures 2017–21 sont conservées ; 1 706 ajustables après minimum de calibration. Réemploi de la source Coin Metrics vérifiée par BLOCKCLOCK, convention de trois jours après la clôture du jour réseau, pas de preuve du vintage original. Le ratio calculé porte sur la somme des *moyennes journalières* de frais par transaction, pas sur la masse de frais payée sur tous les blocs. Fix du signe attendu dans une fixture de deux demi-fenêtres avant données réelles ; mécanisme inchangé. Fixtures : charges différentes à transactions égales, conservation d'ordre, échelle, édition future, zéro de frais et trou exact. Deux exécutions, métriques et archive privée identiques. Réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_146_DENSITY.md) · [Code](/research/s3r_d1/density_d1_146.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.density_d1_146 --private network_sources --out daily146
```
