# D1-275 RANKFALL — antériorité des mouvements de rang

[Protocole](../../../research/s3r_d1/PROTOCOL_275_RANKFALL.md) · [Code](../../../research/token_grammar/rankfall_d1.py) · [Mesures](metrics.json)

Quatre rapports sur les paires de retours de 24 H1 closes. Inverser le parcours artificiel conserve les marges mais change trois champs signés. Comparaison à gabarit immuable, aux marges et au témoin à deux blocs centraux intervertis. Deux relectures identiques.

1 826 origines : **53,715 %** contre **54,521 % TWIN**, 54,037 % pour les marges et 53,893 % pour le témoin réordonné. 41 décisions modifiées. Delta contre TWIN −0,805 point (IC95 −1,484 à −0,057), contre témoin réordonné −0,178 (−0,716 à +0,381). Aucun gain, réglage ou réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.rankfall_d1 --out out/d1-275`.
