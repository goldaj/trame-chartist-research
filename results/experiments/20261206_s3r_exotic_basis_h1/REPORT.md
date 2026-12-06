# H1-134 · BASIS-H1 : ajouter Binance à CUT ne donne pas de gain

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/943a4288b9edab36998670892d184eb2d598ed79/research/s3r_exotic/PROTOCOL_134_BASIS_H1.md) · [Code](../../../research/s3r_exotic/basis_h1.py) · [Mesures](metrics.json).

La cible reste le signe Bitstamp BTC/USD H+1 sur les 43 800 origines 2017–21. Les signaux de divergence Bitstamp/Binance sont décalés d'une heure. Le Ridge qui les prend en entrée est comparé aux témoins sur les mêmes dates d'apprentissage et mêmes origines. Repli vers CUT historique si couverture insuffisante ; aucune origine retirée.

| Variante | Précision équilibrée (%) | Brier |
|---|---:|---:|
| BASIS H1 | 55,09 | 0,246197 |
| CUT canonique (tout TRAIN) | 55,71 | 0,245642 |
| CUT sans nouvelle variable, même TRAIN limité | 55,11 | 0,246164 |
| Retours Bitstamp seuls, même TRAIN limité | 55,34 | 0,246077 |
| Écarts entre places retardés d’un jour, même TRAIN limité | 55,11 | 0,246186 |

La perte par rapport à CUT complet apparaît déjà quand on réduit l'apprentissage aux dates couvertes par les deux places (55,11 %). À dates TRAIN identiques, les écarts entre places ne réparent pas cette perte : −0,015 point face à CUT sans nouveaux champs (IC apparié [−0,124 ; +0,085] point), −0,248 point face au témoin Bitstamp seul. Aucun gain qualifié. Ce test ne contredit pas les diagnostics XV de transfert des prévisions déjà gelées ; c'est un test différent sur la valeur supplémentaire d'un nouveau champ.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.basis_h1 --manifest input-manifest.json --private crossvenue02 --out exotic134`. CPU, Python 3.12.16/NumPy 2.3.5, Bitstamp et Binance XV02 vérifiés. Fixtures de signe, trou et retard; deux répétitions identiques octet pour octet, référence CUT reproduite. Agrégats uniquement. Réserves intactes et aucune action de trading.
