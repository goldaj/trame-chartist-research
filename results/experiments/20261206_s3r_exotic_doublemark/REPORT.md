# H1-137 · DOUBLEMARK : deux étiquettes par heure n'améliorent pas CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/145d18419b3d36614dc53bee0543538ba1231940/research/s3r_exotic/PROTOCOL_137_DOUBLEMARK.md) · [Code](../../../research/s3r_exotic/doublemark.py) · [Mesures](metrics.json).

Sur les mêmes 43 800 origines H1 2017–21, la supervision 50:50 des étiquettes natives Bitstamp et Binance appariées à TRAIN donne **55,6323 %** contre **55,7143 %** pour CUT (−0,082 point, IC 95 % apparié [−0,168 ; +0,004]). Mélange à 25 % : 55,6667 % ; prévalence mensuelle constante 55,7116 % ; labels Binance permutés dans leur mois 55,7456 %, témoin descriptif. Le mélange principal ne gagne aucune année face à CUT. Aucun critère corrigé n'est franchi. Le Brier est aussi légèrement moins bon que celui de CUT.

Une seule entrée et le même poids total par heure. Le label Binance est injecté uniquement dans TRAIN et n'est jamais utilisé à l'inférence ; l'évaluation ne réétiquette aucune cible. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.doublemark --manifest input-manifest.json --private crossvenue02 --out exotic137`. CPU, Python 3.12.16/NumPy 2.3.5, fixtures de couverture et invariance au futur ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
