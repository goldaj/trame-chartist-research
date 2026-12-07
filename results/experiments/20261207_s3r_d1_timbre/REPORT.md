# D1-158 TIMBRE

**54,09 %** avec deux enveloppes d'intensité (prix et volume), sous **54,52 %** pour TWIN et **54,19 %** avec volume uniforme ; volume tourné de six heures **53,53 %**. Δ vs TWIN −0,432 point, IC95 % apparié mensuel [−1,447 ; +0,644], une année favorable sur cinq. 81 décisions changées (4,48 % de masse équilibrée), trop peu même en les corrigeant toutes pour atteindre le seuil de 70 %. Brier 0,247772 contre 0,247736. L'enveloppe réelle ne bat ni la référence ni l'enveloppe uniforme.

Le profil compare la concentration en heure des deux séries mais ne présume pas que le volume est un flux signé. 1 826 clôtures 2017–21 ; mêmes quatre champs et même seuil. TWIN est reproduit exactement. Deux exécutions, métriques et archive privée identiques ; fixtures profils égaux, décalage, échelle, écart de calendrier et édition future. Réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_158_TIMBRE.md) · [Code](/research/s3r_d1/timbre_d1_158.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.timbre_d1_158 --out daily158
```
