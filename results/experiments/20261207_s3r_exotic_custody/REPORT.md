# H1-232 CUSTODY

**55,728 %** en départageant CUT et la lecture sans les cinq dernières minutes via l'écart de marque–indice, **55,714 %** pour CUT. Le témoin sans écart (55,719 %) est proche ; l'écart retardé de 24 h fait mieux (55,761 %, hausse brute non probante face à CUT). Δ candidat vs CUT +0,014 point, IC95 % apparié mensuel [−0,018 ; +0,052]. 90 corrections, 84 nouvelles erreurs, 174 décisions changées. Brier 0,245638 contre 0,245642 ; aucun apport établi.

1 791 désaccords éligibles sur 43 800 origines (masse équilibrée 4,09 %), soit déjà sous les 4,29 points nécessaires à 60 % même si chaque désaccord éligible était corrigé sans erreur nouvelle. Quatre mois gagnants sur dix utilisables face à CUT, un sur dix face au témoin retardé. Le protocole garde CUT hors désaccord et ne suppose pas de signaux futurs. Les 24 archives horaires de dérivé Binance sont épinglées à H1-230, prix de marque non exécutable. CUT et CENSOR sont alignés bit à bit pour la référence, les dates, les étiquettes et le seuil.

Deux exécutions, métriques et archive privée identiques ; fixtures future édition, date manquante, table de faible soutien et étiquettes non lues en test. Réserves 2022–26 intactes. [Sources Binance épinglées](../20261207_s3r_exotic_perpdistance/perpdistance-pins-2021.json) · [Protocole avant calcul](/research/s3r_exotic/PROTOCOL_232_CUSTODY.md) · [Code](/research/s3r_exotic/custody_h1_232.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.custody_h1_232 --private perpdistance_sources --pins results/experiments/20261207_s3r_exotic_perpdistance/perpdistance-pins-2021.json --out exotic232
```
