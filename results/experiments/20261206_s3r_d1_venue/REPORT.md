# D1-58 · VENUE : la fin de journée aide aussi sur les clôtures Binance

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/ddc3f949bcb58e83af992c3523f186dfa435aeaf/research/s3r_d1/PROTOCOL_58_VENUE_D1.md) · [Code](../../../research/s3r_d1/venue.py) · [Mesures](metrics.json) · [Qualification Binance H1](../20261206_s3r_exotic_binance_full/REPORT.md).

Sur 1 826 origines D1 du modèle, 1 595 sont à l'intérieur des bornes du corpus quotidien Binance avec deux fins possibles et **1 533** sont appariées avec deux jours de 24 heures complets. **97,65 %** de concordance des signes natifs. Prévisions TWIN et version censurée à −3 h inchangées.

| Cible (mêmes 1 533 jours) | TWIN (%) | Censuré (%) | Écart (points) | IC 95 % (points) |
|---|---:|---:|---:|---:|
| Bitstamp BTC/USD | 54,30 | 50,71 | +3,59 | [+1,24 ; +5,90] |
| Binance Spot BTC/USDT | 54,46 | 49,79 | +4,66 | [+2,48 ; +6,84] |

L'écart est **plus grand** sur Binance de +1,07 point, IC apparié [+0,40 ; +1,81] point. Cette variation ne signifie pas que TWIN est significativement meilleur sur Binance : les deux TWIN ont des scores proches, le censuré baisse surtout. Le contraste de fin de bougie se retrouve aussi sur cette cote au jour, contrairement à l'atténuation mesurée en H1. Quotes différentes et échantillon de dates commun, pas de validation temporelle ni d’inférence de rentabilité. Le score TWIN et l'objectif 70 % du programme canonique ne changent pas.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.venue --private crossvenue02 --out daily58`. Utiliser uniquement les archives originales H1-XV02 et les prévisions privées D1-38/39 vérifiées. Python 3.12.16, NumPy 2.3.5, CPU. Fixture de jour incomplet et replay identique octet pour octet. Agrégats uniquement. Réserves intactes et aucune action de trading.
