# H1-225 PRINTTIME

**55,665 %** en lisant le chemin depuis une publication CPI, sous **55,714 %** pour CUT ; variantes retardées d'une et de deux semaines **55,685 %** et **55,738 %**. Δ vs CUT −0,049 point, IC95 % apparié mensuel [−0,123 ; +0,021], aucune des cinq années devant CUT. 137 décisions changent sur 43 800 origines (0,314 % de masse équilibrée), trop peu pour les 60 % même toutes corrigées. Brier 0,245729 contre 0,245642 ; pas de gain. Sur 4 176 heures ajustables du candidat, 54,42 % contre 54,93 %.

La date de chacun des 60 communiqués vient de [l’index BLS](https://www.bls.gov/bls/news-release/cpi.htm), pas d'une série révisée d'inflation. Convention 16 h UTC, pas l'heure originale archivée événement par événement ; [exemple](https://www.bls.gov/news.release/archives/cpi_02102021.htm). Ni surprise CPI ni anticipation des données mesurées ici, seulement la réaction de prix déjà observée. Le contrôle quatorze jours a 4 296 heures éligibles vs 4 320 pour le candidat et sept jours ; la borne de 2022 est conservée.

Deux exécutions, métriques et archive privée identiques ; fixtures : disponibilité, expiration, trou, échelle, édition future et étiquettes. Réserves 2022–26 intactes. [Dates publiques compactes et épinglées](cpi-dates-2017-2021.json) · [Protocole avant calcul](/research/s3r_exotic/PROTOCOL_225_PRINTTIME.md) · [Code](/research/s3r_exotic/printtime_h1_225.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.printtime_h1_225 --private results/experiments/20261207_s3r_exotic_printtime/cpi-dates-2017-2021.json --out exotic225
```
