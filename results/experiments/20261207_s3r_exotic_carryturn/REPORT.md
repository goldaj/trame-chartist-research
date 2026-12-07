# H1-371 CARRYTURN — changement de chef de file du financement à H+1

[Protocole](../../../research/s3r_exotic/PROTOCOL_371_CARRYTURN.md) · [Code](../../../research/token_grammar/carryturn_h1.py) · [Mesures](metrics.json)

Sur 43 800 origines, dont 16080 ajustables : écart ETH–BTC **55,688 %**, CUT **55,714 %**, BTC seul **55,687 %**, ETH seul **55,700 %**, écart retardé **55,700 %**. 137 décisions changent ; baisse de −0,026 point face à CUT (IC95 de −0,076 à +0,026). Aucune supériorité face aux contrôles. Brier légèrement dégradé face à CUT. Pas de promotion pour ce mécanisme sur les deux horizons.

Archives figées, aucun téléchargement, fixtures de causalité et deux relectures identiques. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.carryturn_h1 --out out/h1-371`.
