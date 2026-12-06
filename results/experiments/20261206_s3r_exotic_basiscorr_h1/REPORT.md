# H1-135 · BASISCORR-H1 : léger gain brut, aucun remplacement de CUT

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/2ea14a9e57f543f9f271dabf9b954ccc73d50d2b/research/s3r_exotic/PROTOCOL_135_BASISCORR_H1.md) · [Code](../../../research/s3r_exotic/basiscorr_h1.py) · [Mesures](metrics.json).

Sur les mêmes 43 800 origines H1 2017–21, la correction par les écarts Bitstamp–Binance appliquée à CUT gelé atteint **55,7638 %** (CUT **55,7143 %** ; +0,0495 point, IC 95 % apparié [−0,016 ; +0,118] point). Deux années gagnées sur CUT. Témoin de correction Bitstamp seul 55,5767 %, témoin de divergence retardée d'un jour 55,6812 %. Seul le contraste avec la correction Bitstamp seule passe le critère préfixé (+0,187 point, borne corrigée +0,035 point, quatre années gagnées). On n'établit pas de gain sur CUT ni contre une divergence retardée ; Brier légèrement moins bon que CUT.

Les corrections utilisent uniquement les résidus de prévision CUT hors pli des années précédentes avec embargo de vingt heures. Le modèle principal conserve son apprentissage d'origine, et la comparaison conserve toutes les origines. Aucune promotion.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.basiscorr_h1 --private crossvenue02 --out exotic135`. Requiert les preuves privées CUT-54 et archives Binance XV02. CPU, Python 3.12.16/NumPy 2.3.5, fixtures de repli, contrôle d'origine décalée et invariance au futur ; deux répétitions identiques octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
