# H1-570 QUANTILECHASE

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/quantilechase_h1.py). Deux cumuls dans la même fenêtre minute fermée : volume et amplitude des corps en log. Le token donne les écarts entre les instants des quartiles, distincts des simples centres de masse. La rotation appariée conserve les mesures de volume et compare des horaires différents. Fixture stable à histogramme exact et transformation postérieure exclue.

43 800 origines, 43 764 couvertes, 42 365 ajustées. Sur celles-ci, **5 338** (12,6 %) ont les trois quartiles des deux horloges à moins de deux minutes l'un de l'autre. La rotation change 42 158 tokens ; les marges seules modifient 224 décisions. Précision équilibrée **55,666 %**, rotation 55,693 %, marges 55,615 %, CUT **55,714 %**. Delta CUT −0,048 point, IC95 % par mois [−0,136 ; +0,037]. Brier 0,245607 contre 0,245642 CUT et 0,245605 rotation. Aucun gain établi.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.quantilechase_h1 exotic570/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
