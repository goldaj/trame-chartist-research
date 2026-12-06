# H1-139 · BINANCEMARK : l’asymétrie du prix de départ se retrouve sur Binance

[Protocole avant récupération](https://github.com/goldaj/trame-chartist-research/blob/7473b3104ba7e3518f8afd532f082e2cb3cd871d/research/s3r_exotic/PROTOCOL_139_BINANCEMARK.md) · [Code](../../../research/s3r_exotic/binancemark.py) · [Mesures](metrics.json).

Cinq fichiers [M1 Spot Binance BTC/USDT](https://github.com/binance/binance-public-data), novembre 2017–21 (10,6 Mo compressés), contrôlés par empreinte. Les deux prix natifs doivent valider une correspondance à 1 pb entre H1 et la dernière M1, avec les cinq M1 complètes à chaque extrémité. **3 574 heures** communes sur 3 590 candidates. Prévisions CUT et censurée inchangées.

| Marque sur les mêmes 3 574 heures | CUT (%) | Censuré (%) | Écart plein−censuré (points) |
|---|---:|---:|---:|
| Bitstamp, vraie clôture | 55,45 | 53,26 | +2,19 |
| Binance, vraie clôture | 54,06 | 52,93 | +1,13 |
| Binance, départ médian cinq minutes | 52,30 | 52,96 | −0,66 |
| Binance, arrivée médiane cinq minutes | 54,16 | 53,13 | +1,03 |
| Binance, deux extrémités médianes | 52,73 | 53,55 | −0,82 |

Sur Binance, remplacer le départ seul réduit l'écart de **1,79 point** (IC apparié corrigé [−2,52 ; −1,06]). Remplacer l'arrivée seule : −0,11 point, IC [−0,78 ; +0,57]. L'asymétrie mesurée auparavant sur Bitstamp se reproduit sur l'autre plateforme dans ce diagnostic. Cela ne permet pas de trancher entre microstructure, horaire et autres causes, ni de modifier la cible. L'écart Binance aux deux closes réels est positif en brut mais son IC 95 % inclut zéro sur ce lot (contrairement à XV02 sur un lot plus large).

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.binancemark --private binance_minute_5 --hours crossvenue02 --out exotic139 --fetch` (sans `--fetch` pour rejouer depuis les archives privées originales). CPU, Python 3.12.16/NumPy 2.3.5, vérifications H1/M1 et deux agrégats identiques octet pour octet. Prix, prévisions et labels par date privés, réserves intactes et aucun ordre.
