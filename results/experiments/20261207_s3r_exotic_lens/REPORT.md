# H1-221 LENS

Sur 43 800 origines BTC horaires (2017–21), la proximité des nombres ronds USD donne **55,681 %**, sous CUT (**55,714 %**) et sous les grilles translatées d'un tiers (**55,709 %**) et d'un demi (**55,760 %**, hausse brute non probante face à CUT). Δ du candidat vs CUT −0,034 point, IC95 % apparié mensuel [−0,094 ; +0,029] ; 20 mois gagnants sur 59 ajustables et 201 décisions changées (0,46 % de masse équilibrée), trop peu même en les corrigeant toutes pour atteindre 60 % sur cette cohorte. Brier 0,245659 contre 0,245642 ; aucun apport établi.

Le champ de distance est un ratio au pas. La construction reconnaît les noms décimaux et n'est invariante qu'aux changements d'échelle par puissance de dix, pas à une conversion de devise. Des regroupements plus fins dans des données de carnet ne sont pas testés ici. Fixtures : bornes signées, repère proche, grille décalée, échelle décimale, édition future, trou horaire, isolation des labels de calibration. Deux exécutions, métriques et archive privée identiques.

[Protocole avant calcul](/research/s3r_exotic/PROTOCOL_221_LENS.md) · [Code](/research/s3r_exotic/lens_h1_221.py) · [Métriques](metrics.json). Réserves 2022–26 intactes ; résultat exploratoire sans trading.

```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.lens_h1_221 --out exotic221
```
