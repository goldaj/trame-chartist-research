# D1-62 · TRADEMASS : taille de transaction sans gain sur TRAIN apparié

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/3c1ee73323b36ceb2832af1b33049bc9c9ecfc1b/research/s3r_d1/PROTOCOL_62_TRADEMASS_D1.md) · [Code](../../../research/s3r_d1/trademass.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, ajouter la variation de taille moyenne des transactions Binance Spot donne **54,49 %**, exactement la même précision équilibrée que TWIN à TRAIN égal, quoique les décisions ne soient pas identiques (IC apparié [−0,37 ; +0,38] point, une année gagnée et des différences mensuelles). TWIN complet est à **54,52 %**, le témoin par nombre de transactions est à **54,71 %**, celui par volume à **54,68 %**. Aucun contraste corrigé en faveur de la taille moyenne. Les témoins un peu plus hauts sont des constats descriptifs et ne sont pas promus.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.trademass --private crossvenue02 --out daily62`. Requiert les archives privées Binance XV02. CPU, Python 3.12.16/NumPy 2.3.5, fixtures d'unité et d'heure manquante, deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
