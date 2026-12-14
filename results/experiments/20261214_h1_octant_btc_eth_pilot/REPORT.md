# H1 · Octants BTC/ETH : l’horloge change, pas la qualité de prévision

Sur **4 416 heures** au second semestre 2021, CUT fait **54,950 %** et le bras BTC/ETH **54,949 %** : 2 erreurs corrigées, 2 créées. À frontière identique, la direction BTC seule atteint **55,017 %**, un écart de +0,068 point sur CUT dont l’intervalle par blocs inclut zéro. Le témoin à fermeture par extrêmes choisit zéro sur TRAIN. Pas de signal établi.

4 384 fenêtres ont les deux séries complètes. Parmi elles, 927 ferment strictement, chacune après le témoin marginal ; 4 370 ferment au sens marginal. La différence de découpage est donc réelle, mais n’améliore pas ce décodeur. À horloge identique, le témoin BTC seul n’utilise pas les directions ETH dans le score du token, mais conserve les dates de clôture déterminées par ETH : ce n’est pas un système BTC seul de bout en bout.

[Archives spot Binance](https://data.binance.vision/?prefix=data/spot/monthly/klines/) : 24 ZIP aux empreintes dans le code ; 4 clôtures non canoniques écartées sur chacun des deux actifs. Marge fixe d’une heure avant l’origine, pas de mesure de la réception. Même chronologie et mêmes cas, y compris les fenêtres absentes qui conservent CUT. Ce score local n’est pas la référence 2017–21 ; aucun modèle retenu.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py DOSSIER_DES_24_ZIP CUT.npz` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).