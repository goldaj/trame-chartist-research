# TRAME J+1 : rotation des poids d'entraînement à concentration constante

Les poids réels restent moins bons que la majorité de leurs témoins réassignés, **mais les témoins typiques restent eux-mêmes sous l'ajustement uniforme**. Les deux explications restent plausibles : une concentration des poids réduit l'information utile, et leur affectation aux dates peut aggraver le résultat. Ce test n'isole pas causalement leur contribution.

| Poids TRAIN | BA réelle | Placebo médian | Étendue des placebos | Placebos ≥ réel | Placebos ≥ TWIN |
|---|---:|---:|---:|---:|---:|
| Accent sur grandes amplitudes | 53,259 % | 54,065 % | 50,078–57,518 % | 25/32 | 2/32 |
| Accent sur petites amplitudes | 54,426 % | 55,154 % | 51,181–57,895 % | 21/32 | 3/32 |

Même TWIN (56,317 %), même correction uniforme (55,909 %), mêmes 731 jours BTC 2020/21. Chaque placebo garde strictement la masse et la distribution des poids par année TRAIN et vraie direction, donc aussi la concentration globale ; il modifie l'affectation dans ces groupes. Les rotations sont dépendantes et portent sur un seul lot déjà exploré. Les maxima ne sont pas des gains validés et ces proportions ne sont pas des p-valeurs. Aucun modèle ou seuil choisi, réserve fermée.

Rejouer avec Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0 : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive-bitstamp> <daily39.npz>`. [Protocole](PROTOCOL.md), [code](run.py), [résultats numériques](metrics.json). Empreintes avant calcul : protocole `b8a7235d96201cba322caa13b18cd19fcd47e7241d10e7254b2448139659a4a3` et code `06ef0d3b717293091172d6a9cd4affc99f6d534b1c8e57ae9858199b8051c008`. Aucune donnée privée publiée.
