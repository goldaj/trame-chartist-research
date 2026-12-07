# D1-148 AFTERRELEASE

**54,90 %** en prenant la trajectoire depuis la publication d'une version Bitcoin Core comme contexte, **54,52 %** pour TWIN, **54,37 %** et **54,45 %** pour les témoins retardés de sept et quatorze jours. Δ vs TWIN +0,381 point, IC95 % par mois appariés [−0,355 ; +1,154] points ; trois années gagnantes sur cinq, 39 décisions changées. Brier 0,247827 contre 0,247736. Aucun gain établi.

Sur les 124 clôtures ajustables (164 éligibles avant minimum de calibration), la direction vaut 54,84 % contre 49,17 % ; IC95 % de la différence [−4,91 ; +15,46] points, beaucoup trop large, et le Brier se dégrade. Les fenêtres couvrent 9,03 % de la masse équilibrée, sous les 15,48 points nécessaires à 70 % même si toutes les décisions de ce support étaient corrigées. Le résultat ne mesure pas l'effet causal des annonces, ni l'heure de première publication hors GitHub.

1 826 clôtures 2017–21 ; deux exécutions, métriques et archive privée identiques ; fixtures retard, expiration, trou, échelle, édition future et étiquettes. Réserves 2022–26 intactes. [Métadonnées publiques compactes et épinglées](../20261207_s3r_exotic_releaseclock/bitcoin-core-publications-2017-2021.json) · [Protocole avant calcul](/research/s3r_d1/PROTOCOL_148_AFTERRELEASE.md) · [Code](/research/s3r_d1/afterrelease_d1_148.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.afterrelease_d1_148 --private results/experiments/20261207_s3r_exotic_releaseclock/bitcoin-core-publications-2017-2021.json --out daily148
```
