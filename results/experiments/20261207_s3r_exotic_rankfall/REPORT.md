# H1-362 RANKFALL — antériorité des rangs horaires

[Protocole](../../../research/s3r_exotic/PROTOCOL_362_RANKFALL.md) · [Code](../../../research/token_grammar/rankfall_h1.py) · [Mesures](metrics.json)

Transfert sans réglage de D1-275. Quatre rapports sur 24 H1 closes. Deux relectures sont identiques. 43 800 origines : **55,693 %** contre **55,714 % CUT**, 55,700 % avec les marges, 55,646 % après permutation des deux blocs centraux. 189 décisions changent. Delta contre CUT −0,021 point (IC95 −0,078 à +0,039), contre ordre modifié +0,047 (IC95 brut +0,000 à +0,093, borne corrigée sous zéro). Aucun gain démontré ou modèle promu ; réserves intactes. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.rankfall_h1 --out out/h1-362`.
