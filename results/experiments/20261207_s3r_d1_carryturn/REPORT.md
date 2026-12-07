# D1-290 CARRYTURN — changement de chef de file du financement

[Protocole](../../../research/s3r_d1/PROTOCOL_290_CARRYTURN.md) · [Code](../../../research/token_grammar/carryturn_d1.py) · [Mesures](metrics.json)

Sur 1 826 origines, dont 610 ajustables : écart ETH–BTC **53,665 %**, TWIN **54,521 %**, BTC seul **54,300 %**, ETH seul **54,046 %**, écart retardé **54,190 %**. 49 décisions changent ; baisse de −0,856 point face à TWIN (IC95 de −1,745 à −0,096). Aucune supériorité au-dessus des contrôles. Brier également sous-performant face à TWIN. Ne pas retenir la règle.

Archives figées, aucun téléchargement, fixtures de causalité et deux relectures identiques. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.carryturn_d1 --out out/d1-290`.
