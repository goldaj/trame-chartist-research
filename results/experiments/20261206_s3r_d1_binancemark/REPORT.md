# D1-65 · BINANCEMARK : le prix de départ compte également à l'échelle jour

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/e036b5ed6fc7bdc482f1068de305820d2971fd3c/research/s3r_d1/PROTOCOL_65_BINANCEMARK_D1.md) · [Code](../../../research/s3r_d1/binancemark.py) · [Mesures](metrics.json).

Sur **1 533 journées appariées**, chacune avec deux journées Binance complètes comme D1-58, mêmes prévisions TWIN et censurée trois heures, mêmes dates et seuils. Remplacer le prix de clôture par une médiane des trois dernières heures à une ou deux extrémités, uniquement pour le diagnostic.

| Cible (mêmes jours) | TWIN (%) | Censuré (%) | Écart plein−censuré (points) |
|---|---:|---:|---:|
| Bitstamp, vraie clôture | 54,30 | 50,71 | +3,59 |
| Binance, vraie clôture | 54,46 | 49,79 | +4,66 |
| Binance, départ médian trois heures | 52,48 | 50,97 | +1,51 |
| Binance, arrivée médiane trois heures | 54,41 | 50,05 | +4,35 |
| Binance, départ et arrivée médians | 52,79 | 50,71 | +2,08 |

L'écart diminue de **3,15 points** si seul le départ est lissé (IC apparié corrigé [−4,53 ; −1,92]), contre **−0,31** si seule l'arrivée l'est (IC [−1,24 ; +0,57]). Comme sur Bitstamp D1-44 et Binance H1-139, l'effet dépend principalement de la marque de départ. L’heure de clôture, la composition de la série et d'autres facteurs restent confondus : aucun mécanisme n'est démontré et la cible officielle ne change pas. 

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.binancemark --private crossvenue02 --out daily65`. Requiert les preuves privées D1-38/39 et Binance XV02. CPU, Python 3.12.16/NumPy 2.3.5, fixtures de fin UTC et jour incomplet, agrégat reproduit octet pour octet. Prix, labels et prévisions par date privés, pas de réserve ou d’action marché.
