# Prochain token multi-actifs : distribution jointe plutôt que quatre marges

Protocole préalable [25c63c2](https://github.com/goldaj/trame-chartist-research/commit/25c63c29311ec5646965e2107453cc06679905f7). 16 archives Bitstamp natives BTC/ETH/XRP/LTC, 728 TRAIN/731 TEST jours communs 2018–21, zéro exclusion volume. Fixture : chaîne complète à pseudo-masse Dirichlet compatible égale la distribution jointe exacte, toutes distributions normalisées ; PASS. Deux calculs identiques. Les chaînes énumèrent les 16 futurs hypothétiques ; jamais de vraie direction future comme covariable. 

| Modèle | Token entier top1 % | NLL nats | Borne gain NLL vs OWN | BTC BA % | ETH BA % | XRP BA % | LTC BA % | Borne Δ BTC vs OWN pp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PRODUCT-ROOT | 3.830 | 2.79283 | -0.03376 | 50.000 | 50.000 | 50.000 | 50.000 | -10.355 |
| JOINT-ROOT | 29.412 | 1.99482 | 0.70380 | 50.000 | 50.000 | 50.000 | 50.000 | -10.355 |
| PRODUCT-OWN | 26.813 | 2.77736 | 0.00000 | 57.362 | 55.271 | 56.684 | 53.245 | 0.000 |
| PRODUCT-WORLD | 33.379 | 2.80798 | -0.05023 | 57.515 | 53.158 | 56.366 | 53.628 | -1.432 |
| JOINT-WORLD | 36.389 | 2.07081 | 0.62558 | 57.515 | 53.158 | 56.875 | 53.628 | -1.432 |
| CHAIN-FWD | 36.389 | 2.08433 | 0.60610 | 57.515 | 53.158 | 56.875 | 53.628 | -1.432 |
| CHAIN-REV | 36.389 | 2.07881 | 0.61088 | 57.518 | 53.158 | 56.366 | 53.628 | -1.819 |
| CHAIN-PAIR | 36.799 | 2.20782 | 0.46419 | 57.515 | 53.158 | 56.366 | 53.628 | -1.432 |

**Le token collectif a un vrai gain descriptif de représentation** : CHAIN-PAIR 36,799 % de tokens entiers reconnus, PRODUCT-OWN 26,813 %, +9,986 points. JOINT-WORLD 36,389 %, NLL 2,071 au lieu de 2,777 (borne gain +0,626 nats). Cependant le témoin statique JOINT-ROOT (aucun contexte temporel) est encore meilleur en log loss : 1,995 nats ; top1 29,412 %. La dépendance simultanée des actifs n'est donc pas en elle-même une meilleure prévision directionnelle. CONDITION WORLD BTC 57,515 % contre OWN 57,362 %, 54 décisions changées, borne −1,432 points ; CHAIN-REV 57,518 % et borne −1,819. Aucun gain BTC confirmé. ETH baisse par rapport à OWN. La chaîne n'apporte pas de NLL meilleur que la table jointe directe sur ce petit univers de 16 états, contrairement à l'espoir d'une factorisation plus parcimonieuse. Les performances par année et Brier, corrections et dégradations sont dans metrics.json.

Conclusion : l'idée d'un token des actifs combinés est validée comme représentation statistique sur ce lot, pas comme moyen de franchir 60 % directionnels. Avant extension, séparer gain d'anticipation temporelle contre JOINT-ROOT et capacité à réparer les erreurs BTC. TWIN non apparié, réserve fermée, aucune source Binance, aucune promotion. Reproduction `python runner.py <BTC2018/19> <BTC2020/21> <ETH2018/19> <ETH2020/21> <XRP> <LTC>`. Aucun prix, poids ni décisions individuelles publiés.
