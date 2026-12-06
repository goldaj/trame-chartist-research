# D1-60 · BASISCORR : corriger TWIN sans le réentraîner n’aide pas

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/ec02a58d70e259f78c58835cd471964641142984/research/s3r_d1/PROTOCOL_60_BASISCORR_D1.md) · [Code](../../../research/s3r_d1/basiscorr.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, la correction apprise sur les erreurs passées, avec les mêmes quatre champs que D1-59, atteint **53,87 %** de précision équilibrée contre **54,52 %** pour TWIN gelé (−0,65 point, IC 95 % apparié [−1,55 ; +0,21]). La correction sur Bitstamp seul donne 53,74 %, avec la divergence retardée d'un jour 54,52 %. Les résidus d'entraînement viennent seulement de plis précédents avec embargo de vingt jours, et le modèle principal conserve son apprentissage d'origine. Aucun gain annuel sur TWIN, aucune comparaison corrigée ne justifie une promotion. Le Brier légèrement meilleur de la variante avec divergence reste descriptif.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.basiscorr --private crossvenue02 --out daily60`. Requiert les preuves privées D1-38 et les archives Binance XV02. CPU, Python 3.12.16/NumPy 2.3.5, fixtures de repli, affichage des effectifs et invariance au futur ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
