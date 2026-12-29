# Précédence orientée des pairs J+1

[Préenregistrement](PROTOCOL.md) `bfc602a33eccf8870bca9c19fca02a13030d0f7a`. 104 scores (48/48 BA parent exactes, 56 nouveaux), 16 SHA, 4 396 fixtures, 188 préfixes, deux replays identiques 5,427/5,055 s. TRAIN148, deux DEV 2019 et 2020–21 BTC/ETH/XRP/LTC USD. 11/13 valeurs de vote observables dans les fixtures d'ordre. Graphe de trois pairs excluant la cible ; somme des trois précédences nulle, inversion du temps change le signe de chaque score. Aucune notion de délais effectifs ou causalité déduite des archives. 1 000 blocs de 30 jours, seuils fixés avant TEST. Réserve fermée.

| Cible/fenêtre | LAST | COUNT | CENTRAL | LEAD | inverse | rotation | lag7 | seul | max | min | LEAD borne vs LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005 | 51.651 | 53.148 | 52.034 | 52.001 | 50.738 | 50.472 | 52.001 | 51.005 | 51.005 | -3.300 |
| BTC 2020–21 | 57.362 | 57.365 | 57.267 | 55.367 | 54.892 | 56.464 | 56.186 | 56.100 | 57.362 | 57.362 | -4.428 |
| ETH 2019 | 56.510 | 52.652 | 53.767 | 53.375 | 53.375 | 54.953 | 53.786 | 52.474 | 54.061 | 55.432 | -7.479 |
| ETH 2020–21 | 55.271 | 57.356 | 55.644 | 58.049 | 58.049 | 57.066 | 57.040 | 57.605 | 56.624 | 57.979 | 0.172 |
| XRP 2019 | 58.100 | 56.267 | 55.701 | 58.394 | 58.243 | 56.033 | 57.504 | 58.039 | 59.766 | 57.014 | -3.336 |
| XRP 2020–21 | 56.684 | 55.998 | 54.620 | 54.266 | 53.878 | 54.093 | 57.402 | 56.202 | 57.901 | 57.596 | -5.091 |
| LTC 2019 | 53.709 | 54.557 | 56.411 | 54.722 | 55.495 | 56.652 | 56.389 | 54.715 | 53.056 | 55.773 | -2.485 |
| LTC 2020–21 | 53.245 | 51.372 | 53.149 | 51.564 | 50.895 | 51.253 | 53.896 | 51.138 | 53.997 | 52.945 | -3.815 |

BTC : LEAD se distingue de CENTRAL sur 65/142 origines et de COUNT pondéré uniforme sur 64/130, mais récent 55,367 % (47 R/66 D, borne −4,428 vs LAST, −4,167 vs CENTRAL) et rotation 56,464 %. MAX/MIN exact LAST sur les deux fenêtres. ETH récent LEAD 58,049, borne +0,172 pp contre LAST, mais −1,157 contre COUNT et **exactement les mêmes décisions que LEAD-INVERSE dans les deux fenêtres**. Cette identité empirique empêche d'attribuer le score à la direction réelle du graphe ; différence de code 92/150. ETH MAX/MIN respectivement 56,624/57,979 récent, bornes +0,174/+0,502 contre LAST mais négatives contre COUNT. XRP MAX 59,766 en2019 puis57,901 récent, bornes −0,611/−0,122 contre LAST, même si positives vs CENTRAL et COUNT. LTC récent LAG7 53,896 vs LEAD51,564. Aucun des 56 bras nouveaux n'a une borne strictement positive simultanément contre LAST, PEER-SIGN, COUNT et CENTRAL. Aucun transport/60% confirmé. Ne pas régler fenêtre ou rang sur ce lot.

[Code](run.py) · [Agrégats](metrics.json), sans données brutes ni décisions par origine.
