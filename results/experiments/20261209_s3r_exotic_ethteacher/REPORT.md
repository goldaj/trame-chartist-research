# H1-798 ETHTEACHER · Peut-on apprendre à lire Bitcoin en apprenant sur Ether ?

**57,114 %** sur les 7 203 heures communes : le décodeur entraîné sur le sens d'ETH/USDT ne bat pas de façon établie le décodeur entraîné directement sur BTC/USD (**57,109 %**) ni CUT (**57,103 %**). Son avantage nominal sur CUT est **+0,011 point**, IC95 % par mois −0,213 à +0,254. Il change 118 décisions face à CUT : exactement 59 réparations et 59 dégradations.

| Apprentissage → lecture sur BTC/USD | H+1 apparié | Brier apparié |
|---|---:|---:|
| CUT seul | 57,103 % | 0,243939 |
| ETH/USDT, vrais labels ETH | 57,114 % | 0,243972 |
| BTC/USD, vrais labels BTC | 57,109 % | 0,243952 |
| Moyenne 50/50 | 57,156 % | 0,243959 |
| ETH/USDT, labels décalés de 83 heures éligibles | 57,345 % | 0,243856 |

Le témoin décalé bat **en brut** les deux sources : raison de ne pas présenter la proximité des scores comme une preuve de transport. Les labels de sens natifs ETH et BTC se rejoignent dans **83,52 %** des heures appariées, mais les 110 décisions qui diffèrent entre les deux décodeurs confirment qu'ils ne sont pas simplement identiques. Globalement sur 43 800 origines avec repli CUT : **55,716 %** pour le décodeur ETH, contre **55,714 %** CUT. Ni gain absolu confirmé, ni revendication de transfert entre tous marchés, ni inférence financière.

Douze archives spot ETH/USDT H1 de l'année 2020 obtenues via le [dépôt public Binance](https://github.com/binance/binance-public-data/blob/master/README.md) et `https://data.binance.vision/data/spot/monthly/klines/ETHUSDT/1h/`, avec les fichiers `.CHECKSUM` correspondants, 482 187 octets. 8 764 heures ETH admissibles (trois lignes rejetées et éventuelles heures non présentes), 8 582 origines complètement jointes, 7 203 après embargo/minimum. Le professeur ETH voit uniquement ses labels natifs, pas les labels BTC, pour apprendre son ajustement ; CUT reste le repère BTC. Même chronologie pour les deux professeurs ; l'actif, la place et la devise changent à la fois, donc aucune preuve isolée d'un effet d'actif. Invariance causale et échelle contrôlées, deux replays identiques. Réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/ethteacher_h1_798.py). Depuis la racine, ZIP et sommes dans `exotic798/source` : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/ethteacher_h1_798.py exotic798/a`. Aucun prix brut ni résultat par cas republié.
