# H1-611 · PRINTTEXTURE

Sur BTC/USDT et ETH/BTC, le nombre d’échanges et leur taille moyenne sont rapportés à leur propre médiane locale, sans mélanger les devises. On distingue « beaucoup de petits échanges » et « peu de gros échanges », sans y attribuer un type d’acteur. [Schéma Binance](https://github.com/binance/binance-public-data#klines) et empreintes des archives contrôlées par H1-601. 15 855 origines ajustées, 17 240 admissibles avant le seuil TRAIN.

**55,730 % contre 55,714 % CUT** sur toutes les origines, écart +0,015 point, IC95 [−0,068 ; +0,099]. Sur les mêmes 15 855 heures : 55,341 % contre 55,297 % CUT, 55,328 % marges et 55,334 % témoin tourné. 14 955 mots changent contre la rotation, mais seulement neuf décisions (dix contre les marges). Les trois modèles ont un Brier pratiquement identique sur support. Le contraste ne qualifie ni amélioration du repère ni valeur de la coïncidence horaire.

Fixtures de désynchronisation, causalité et unité, deux replays identiques. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.printtexture_h1 exotic611/a` après H1-601. Réserve fermée, cas privés. [Protocole](PROTOCOL.md) · [Métriques](metrics.json) · [Code](../../../research/token_grammar/printtexture_h1.py)
