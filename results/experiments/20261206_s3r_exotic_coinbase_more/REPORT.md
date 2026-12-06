# H1-XV03 · Coinbase élargi : le signal de fin de bougie s'affaiblit sur l'autre place USD

[Protocole avant récupération](https://github.com/goldaj/trame-chartist-research/blob/d0e7e34bfd2153b3696fa5057ff22ad189f43981/research/s3r_exotic/PROTOCOL_XV03_COINBASE_MORE.md) · [Code](../../../research/s3r_exotic/coinbase_more.py) · [Mesures](metrics.json).

Vingt semaines préfixées de février, avril, août et novembre 2017–21 ; aucune des cinq semaines du premier pilote de juin n’est réutilisée. Cours H1 Spot BTC/USD de l'[API Coinbase officielle](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles). **3 320/3 320 heures admissibles appariées**, 3 074 signes natifs identiques, **92,59 %**. CUT et sa version censurée de cinq minutes restent gelés.

| Cible (mêmes 3 320 heures) | CUT (%) | Censuré 5 min (%) | Écart plein−censuré (points) | IC 95 % apparié (points) |
|---|---:|---:|---:|---:|
| Bitstamp BTC/USD | 56,30 | 53,46 | +2,85 | [+1,34 ; +4,34] |
| Coinbase BTC/USD | 54,29 | 53,44 | +0,85 | [−0,60 ; +2,30] |

Cette fois, l’écart est visible sur le sous-échantillon Bitstamp. Il s'atténue de **2,00 points** sur Coinbase, IC apparié de la différence [−2,93 ; −1,00]. Coinbase garde un avantage brut de +0,85 point, dont l'intervalle inclut zéro ; ce volet ne suffit pas à démontrer qu'il reste un signal sur cette plateforme. Le résultat montre qu'une partie du contraste ne se transfère pas à une autre cote de même devise, sans établir pourquoi. En contraste, Binance BTC/USDT donnait un transfert partiel avec un échantillon beaucoup plus large. Aucun changement de cible ou de seuil, et aucune preuve hors période.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.coinbase_more --private crossvenue03 --out crossvenue03/analysis --fetch` ; deux replays privés, mêmes empreintes et agrégat byte-identique, prix et prévisions par date privés, pas de réserve ouverte, aucun ordre. Python 3.12.16/NumPy 2.3.5, CPU, téléchargements séquentiels.
