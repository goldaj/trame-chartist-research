# H1-227 RUBATO

**55,711 %** pour l'horloge de lecture adaptée au volume, sous **55,714 %** pour CUT et **55,722 %** pour quatre sous-fenêtres de six heures fixes. Décaler les poids de six heures donne **55,695 %**. Δ vs CUT −0,003 point, IC95 % apparié mensuel [−0,079 ; +0,076], 25 mois gagnants sur 59 ajustables et 343 décisions changées (0,784 % de masse équilibrée), trop peu pour viser 60 % même en les corrigeant toutes. Brier 0,2455973 contre 0,2456420, mais la lecture fixe est également légèrement meilleure (0,2455965). Aucun apport attribué au changement de tempo.

Les trois représentations conservent le même point d'arrivée et le même rendement signé normalisé sur 24 h. Le test isole la redistribution des frontières de lecture selon le volume, pas un effet de l'horloge sur les transactions. Fixtures : conservation terminale à poids décalés, causalité, échelle, écart d'heure et isolation des labels. Deux exécutions, métriques et archive privée identiques ; réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_227_RUBATO.md) · [Code](/research/s3r_exotic/rubato_h1_227.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.rubato_h1_227 --out exotic227
```
