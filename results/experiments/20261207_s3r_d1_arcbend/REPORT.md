# D1-266 ARCBEND — courbure discrète

[Protocole](../../../research/s3r_d1/PROTOCOL_266_ARCBEND.md) · [Code](../../../research/token_grammar/arcbend_d1.py) · [Mesures](metrics.json)

Quatre rapports sur les différences secondes de 24 rendements H1 normalisés. Le cas artificiel distingue deux formes de marges égales. Comparaison à quatre marges et au témoin à deux blocs centraux intervertis. Deux relectures identiques.

1 826 origines : **54,249 %** contre **54,521 % TWIN**, 54,037 % pour les marges, 54,012 % pour le témoin réordonné. Neuf décisions modifiées. Delta contre TWIN −0,271 point (IC95 −0,655 à +0,068), contre témoin réordonné +0,237 (−0,382 à +0,911). Pas de gain établi, réglage ou réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.arcbend_d1 --out out/d1-266`.
