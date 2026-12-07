# D1-145 PALIMPSESTGRID

**53,28 %** pour les traversées d'une enveloppe de cinq jours, sous **54,52 %** pour TWIN, indiscernable du témoin médian arrondi au centième (53,28 %) ; rotation à 53,17 %. Δ vs TWIN −1,237 point, IC95 % mensuel apparié [−2,791 ; +0,387] points, une année gagnante sur cinq. Brier 0,248065 contre 0,247736. 307 décisions changées (16,93 % de masse équilibrée), donc suffisamment en volume pour atteindre théoriquement 70 % si judicieusement choisies, mais le mécanisme réalise une perte. Plus de changements ne dit rien sur la justesse des changements.

Les mêmes 1 826 clôtures 2017–21 sont conservées. Quatre nouveaux champs, témoin médian et rotation de six heures aux mêmes dimensions. Fixtures : même terminal avec trajectoires traversantes distinctes, échelle, édition future et écart de calendrier. TWIN est reproduit exactement. Deux exécutions donnent les mêmes métriques et la même archive privée. Réserves 2022–26 intactes.

[Protocole avant calcul](/research/s3r_d1/PROTOCOL_145_PALIMPSESTGRID.md) · [Code](/research/s3r_d1/palimpsestgrid_d1_145.py) · [Métriques](metrics.json).

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.palimpsestgrid_d1_145 --out daily145
```
