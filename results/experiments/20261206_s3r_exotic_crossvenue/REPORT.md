# H1-XV01 · CROSSVENUE : aucun avantage de fin de bougie visible dans le petit lot apparié

[Protocole avant récupération](https://github.com/goldaj/trame-chartist-research/blob/d7371de435585035bcf46d3fe8d4080dac9d6ac3/research/s3r_exotic/PROTOCOL_XV01_CROSSVENUE.md) · [Code](../../../research/s3r_exotic/crossvenue.py) · [Mesures](metrics.json).

La bibliothèque privée contenait la référence BTC/USD Bitstamp, pas de deuxième marché BTC/USD validé. Cinq semaines de juin 2017–21 fixées avant collecte auprès de l'[API publique Coinbase Exchange](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles), H1 native, sans compte/frais. **830/830 heures admissibles sur l'intersection**. Les deux marchés ont le même signe sur **767/830 (92,41 %)**. Aucun prix lu dans une réserve. Les prévisions Bitstamp gelées sont notées sur chaque marché contre son propre signe close-à-close.

| Cible (mêmes 830 heures) | CUT (%) | Censuré 5 min (%) | Écart plein−censuré (points) | IC 95 % apparié (points) |
|---|---:|---:|---:|---:|
| Bitstamp | 55,18 | 55,41 | −0,23 | [−3,61 ; +2,92] |
| Coinbase | 54,82 | 55,04 | −0,22 | [−3,82 ; +3,31] |

Sur ce petit lot, le gain de +1,37 point mesuré sur l'ensemble historique de Bitstamp est absent même sur Bitstamp. La différence des écarts entre marchés est de +0,01 point, IC 95 % [−1,47 ; +1,44] ; on ne conclut ni au transfert, ni à un signal propre à Bitstamp. La cible officielle et le score complet 55,71 % ne changent pas. Avant un éventuel élargissement, sélectionner d'autres fenêtres et tester si l'écart existe sur l'échantillon Bitstamp apparié avant d'en expliquer le transfert.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.crossvenue --private crossvenue01 --out crossvenue01/analysis --fetch` (sans `--fetch` pour reproduire exactement depuis les réponses privées à l'empreinte publiée ; nécessite les prévisions gelées privées CUT-54/CENSOR-115). Python 3.12.16/NumPy 2.3.5, CPU. Contrôles d'horloge, trou, doublon contradictoire. Une première fixture a corrigé une confusion entre clé de début et clé de fin avant analyse des prix. Deux analyses produisent le même JSON octet pour octet. Prix, labels et prévisions par date privés, pas d'action de trading.
