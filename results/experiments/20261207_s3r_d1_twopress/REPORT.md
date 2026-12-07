# D1-292 TWOPRESS — stress financier et pression sur Bitcoin

[Protocole](../../../research/s3r_d1/PROTOCOL_292_TWOPRESS.md) · [Code](../../../research/token_grammar/twopress_d1.py) · [Mesures](metrics.json)

Sur 1 826 origines, dont 945 ajustables : **54,521 % TWIN**, **53,503 % macro seule**, **54,114 % chaîne seule**, **52,953 % empilement**, **52,859 % interactions**, **52,758 % placebo retardé**. 109 décisions changées pour les interactions. Écart face à TWIN −1,661 point (IC95 de −2,794 à −0,578). Le faible écart face à la concaténation est compatible avec zéro ; le mélange des trois sources ne justifie pas une nouvelle règle. Brier dégradé aussi.

Ce pilote exploite d'anciens capteurs décalés et n'est pas un test du S&P 500, de l'or, de M2 ou d'un effet de halving. Sources épinglées, aucun téléchargement, fixtures coupure/lacune et deux relectures identiques. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.twopress_d1 --out out/d1-292`.
