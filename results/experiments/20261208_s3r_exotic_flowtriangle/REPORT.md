# H1-601 · FLOWTRIANGLE

Les parts du volume quote initié par l’acheteur sur BTC/USDT et ETH/BTC deviennent deux signes sans unité : on mesure fréquence et force des quatre relations sur 16 heures, sans comparer des volumes en unités différentes. [Schéma des fichiers Binance](https://github.com/binance/binance-public-data#klines). Empreintes des 48 archives dans les métriques ; 17 240 heures assez complètes, 15 855 ajustées après minimum TRAIN, aucune ligne à volume total nul sur les fichiers ouverts. Les deux contrats sont des paires spot ; ce ne sont ni les mêmes flux, ni des observations indépendantes de la direction BTC. Fenêtres finissant ≥1 h avant l’origine ; pas de garantie de réception historique.

**55,704 % contre CUT 55,714 %** sur toutes les origines. Sur les seules 15 855 heures ajustables : 55,269 % croisé, 55,297 % CUT, 55,310 % marges seules, 55,258 % témoin tourné. Écart apparié croisé–CUT sur support : −0,028 point, IC95 [−0,122 ; +0,066]. Les 15 855 mots changent quand on désynchronise la pression ETH, mais seulement 28 décisions. Brier presque identique entre croisement réel et décalé. Aucun gain établi.

Fixtures passées et deux exécutions octet à octet, y compris les archives privées. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.flowtriangle_h1 exotic601/a`. La réserve reste fermée.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/flowtriangle_h1.py)
