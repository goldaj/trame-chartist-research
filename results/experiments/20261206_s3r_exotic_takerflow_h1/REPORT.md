# H1-136 · TAKERFLOW-H1 : le flux initiateur Binance ne corrige pas CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/5cb8e5c7015f9bd0a2bc6629ac0d89a69fc3283f/research/s3r_exotic/PROTOCOL_136_TAKERFLOW_H1.md) · [Code](../../../research/s3r_exotic/takerflow_h1.py) · [Mesures](metrics.json).

Sur les mêmes 43 800 origines Bitstamp H1 2017–21, ajouter une correction de flux Binance initiateur décalé d'une heure donne **55,6735 %** contre **55,7143 %** pour CUT gelé, écart −0,041 point (IC apparié [−0,075 ; −0,009]). Les corrections témoins par signe du corps (55,6214 %) ou flux retardé d'un jour (55,6964 %) restent au-dessous de CUT. Une seule année gagnée contre CUT, aucun gain préfixé. Le témoin proxy baisse légèrement le Brier brut sans améliorer les directions. Aucun choix de modèle modifié.

Les données Binance ont été vérifiées dans XV02. Aucun calendrier du marché ajouté ou caché silencieusement : tous les bras reposent sur les mêmes jours d'ajustement des résidus et le même seuil. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.takerflow_h1 --private crossvenue02 --out exotic136`. CPU, Python 3.12.16/NumPy 2.3.5, fixtures de signe, retard, correction et repli ; métriques et archive privée répétées identiquement. Agrégats uniquement. Réserves intactes et aucune action de trading.
