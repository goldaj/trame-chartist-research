# Magnitude relative et extrêmes des marchés pairs (J+1)

**Aucun candidat promu.** 88 évaluations (11 bras × 8 fenêtres), deux replays identiques, 16 SHA, 188 contrôles de préfixe. TRAIN avant juillet 2018, deux fenêtres exploratoires 2019 et 2020–21. Toutes les comparaisons de magnitude sont rationnelles exactes. Pas de donnée 2022–26.

| Marché / fenêtre | LAST | COUNT8 | PEERCOUNT | ABS-RANK | DOMINANT | DOMINANT-LAG | TOP-TWO-SIGN | PEER-EXTREME | PEER-EXTREME-LAG | PEER-RANK | PEER-RANK-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019–2019 | 51.005% | 47.367% | 51.005% | 51.803% | 55.013% | 51.071% | 53.833% | 51.005% | 52.630% | 47.947% | 49.330% |
| BTC 2020–2021 | 57.362% | 55.636% | 57.362% | 50.746% | 54.613% | 49.744% | 53.801% | 57.362% | 54.320% | 54.187% | 51.956% |
| ETH 2019–2019 | 56.510% | 51.904% | 52.652% | 53.632% | 51.720% | 48.643% | 53.904% | 52.817% | 56.510% | 48.351% | 51.563% |
| ETH 2020–2021 | 55.271% | 51.169% | 57.356% | 53.472% | 53.585% | 55.134% | 52.965% | 55.782% | 55.271% | 53.320% | 47.988% |
| XRP 2019–2019 | 58.100% | 53.899% | 56.267% | 54.751% | 56.305% | 54.163% | 52.270% | 57.526% | 58.100% | 51.742% | 56.011% |
| XRP 2020–2021 | 56.684% | 51.982% | 55.998% | 52.908% | 53.590% | 52.914% | 56.393% | 56.979% | 56.684% | 52.365% | 51.533% |
| LTC 2019–2019 | 53.709% | 54.032% | 53.311% | 48.243% | 49.099% | 51.119% | 51.944% | 54.384% | 52.860% | 54.625% | 53.776% |
| LTC 2020–2021 | 53.245% | 55.104% | 54.096% | 53.642% | 49.253% | 48.923% | 49.048% | 52.816% | 50.481% | 51.784% | 49.181% |

BTC DOMINANT 2019 55,013 % contre LAST 51,005 % mais borne −0,959 pp ; récent 54,613 % contre 57,362 %, borne −6,945. PEER-EXTREME reproduit LAST aux deux fenêtres (vérifier le compteur de flips dans le JSON). DOMINANT-LAG récent 49,744 % : l'effet BTC de 2017 de l'autre lot ne survit pas non plus au changement de source/période. Chez ETH le simple PEERCOUNT 57,356 % dépasse PEER-EXTREME 55,782 %. Chez XRP PEER-EXTREME récent 56,979 % contre LAST56,684, borne −1,367 pp. Chez LTC, PEER-RANK 54,625 % en 2019 (borne −3,223 pp vs LAST), mais 51,784 % ensuite. Aucun des 8 nouveaux bras dans les 8 fenêtres n'a une borne strictement positive contre les trois contrôles. Les rangs de magnitude et les retards ne rendent pas stable le choix des actifs pairs. La taille nominale du champ TOP-TWO-SIGN comporte des cellules impossibles ; le lissage reste celui fixé avant calcul. [Préenregistrement](PREREGISTRATION.md) · [Code](run.py) · [Métriques](metrics.json). Pas de prédictions individuelles, poids, données brutes ni nouveau fit sur la réserve.
