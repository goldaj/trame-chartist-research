# D1-147 DSTBRIDGE

**54,61 %** pour les fenêtres civiles de Londres et New York, contre **54,52 %** pour TWIN, **54,24 %** pour l'heure UTC fixe d'hiver et **53,97 %** pour celle d'été. Δ vs TWIN +0,093 point, IC95 % mensuel apparié [−0,280 ; +0,476] points, deux années gagnantes sur cinq ; aucun gain établi. Les deux témoins UTC sont dépassés dans respectivement quatre et cinq années, mais ne franchissent pas le critère statistique simultané. Brier 0,247752 contre 0,247736. Seules 16 directions changent (0,91 % de masse équilibrée), trop peu même en les corrigeant toutes pour atteindre le seuil de 70 % sur cette cohorte.

Parmi les 1 826 clôtures 2017–21, 119 origines ont une paire de fenêtres qui ne correspond ni à la grille d'été ni à celle d'hiver. Ces fenêtres civiles ne sont pas un calendrier d'ouverture de bourse et sont appliquées aux week-ends. Fixtures : deux saisons, désynchronisation, échelle, édition future et écart de calendrier. TWIN est reproduit exactement. Deux exécutions donnent les mêmes métriques et la même archive privée. Réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_147_DSTBRIDGE.md) · [Code](/research/s3r_d1/dstbridge_d1_147.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.dstbridge_d1_147 --out daily147
```
