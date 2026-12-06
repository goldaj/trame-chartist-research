# D1-64 · COTRAIN : apprendre sur deux courbes ne bat pas TWIN

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/e1f91b4a5bb7cdc1624ec50d796570414f3c4ba6/research/s3r_d1/PROTOCOL_64_COTRAIN_D1.md) · [Code](../../../research/s3r_d1/cotrain.py) · [Mesures](metrics.json).

Sur les mêmes 1 826 origines D1 2017–21, ajouter une vue de Binance Spot à demi-poids lors de l'apprentissage donne **54,17 %**, contre **54,52 %** pour TWIN, écart −0,35 point (IC apparié [−0,85 ; +0,19]). Le témoin à courbe Bitstamp dupliquée et labels natifs donne 54,09 % ; le témoin à courbe Binance et label Bitstamp 54,26 %. Une seule année gagnée contre TWIN. Aucun critère corrigé franchi. Le Brier légèrement meilleur du bras à deux vues reste descriptif.

Deux vues ne comptent jamais comme deux jours de TRAIN indépendants. Prévision et cible Bitstamp, couverture journalière vérifiée et poids total par origine conservé. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.cotrain --private crossvenue02 --out daily64`. CPU, Python 3.12.16/NumPy 2.3.5, fixtures d'équivalence à duplication et calendrier incomplet ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
