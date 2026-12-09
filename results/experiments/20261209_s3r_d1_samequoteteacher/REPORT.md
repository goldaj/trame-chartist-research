# D1-714 SAMEQUOTETEACHER · Ether en USD sur la même place

**55,391 % à J+1** lorsque le décodeur est entraîné sur ETH/USD puis appliqué au BTC/USD de la **même** place. TWIN est à **56,317 %** sur les mêmes 731 jours ; l'écart de −0,925 point a un IC95 % mensuel de **−2,437 à +0,449 points**. En gardant la place et la devise constantes, le transport par l'actif seul n'améliore pas la direction dans ce pilote. L'ajustement a le meilleur Brier brut, pas le meilleur rappel équilibré.

| Entraînement → lecture BTC/USD | J+1 sur 731 jours | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | 56,317 % | 0,246579 | — |
| ETH/USD natif | 55,391 % | 0,246503 | 15 / 21 |
| BTC/USD natif | 55,921 % | 0,246584 | 25 / 26 |
| Moyenne 50/50 | 56,320 % | 0,246531 | 18 / 17 |
| ETH/USD, labels TRAIN décalés | 55,260 % | 0,246766 | 15 / 24 |

Les deux actifs prennent la même direction native dans **82,22 %** des jours évalués ; les décodeurs ETH et BTC diffèrent sur 45 décisions. La moyenne 50/50 change 35 directions et n'obtient qu'**une correction nette** par rapport à TWIN. Sur l'ensemble des 1 826 jours (référence inchangée hors support), elle donne 54,529 %, contre TWIN 54,521 %, et le professeur ETH seul 54,156 %. Aucun gain établi.

Quatre archives annuelles [Bitstamp OHLC](https://www.bitstamp.net/api/) ETH/USD (2018–21) avec `step=86400`, `limit=<jours de l'année>`, `end=<1er janvier suivant UTC moins une seconde>` et `exclude_current_candle=true` : 189 986 octets, 1 461 bougies sans rejet. 692 dates d'entraînement communes (2018–19 avec embargo de vingt jours) et 731 dates test classées par clôture cible (2020–21), pas de réentraînement pendant cette évaluation exploratoire. Représentation à 16 jours finissant un jour avant l'origine, date d'ouverture convertie en clôture, mêmes règles pour les deux actifs. Décodeur entraîné sur ETH/USD natif et non conversion d'ETH/BTC ; télescopage des rapports et prédiction d'ETH ne constituent pas une preuve indépendante de direction BTC. Aucun prix après 2021 ni réserve utilisé.

[Protocole](PROTOCOL.md) · [Métriques et provenance](metrics.json) · [Code](../../../research/token_grammar/samequoteteacher_d1_714.py). Depuis la racine, avec les quatre réponses dans `daily714/source` : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/samequoteteacher_d1_714.py daily714/a`. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ou résultat par jour publié.
