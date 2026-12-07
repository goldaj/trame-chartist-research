# H1-361 ARCBEND — la courbure discrète à l’heure suivante

[Protocole](../../../research/s3r_exotic/PROTOCOL_361_ARCBEND.md) · [Code](../../../research/token_grammar/arcbend_h1.py) · [Mesures](metrics.json)

Transfert sans réglage de D1-266. Quatre rapports de différences secondes sur 24 H1 closes. Les fixtures et deux relectures sont identiques. 43 800 origines : **55,701 %** contre **55,714 % CUT**, 55,700 % avec les marges, 55,709 % après permutation des deux blocs centraux. 44 décisions changent. Delta contre CUT −0,014 point (IC95 −0,046 à +0,016), contre ordre modifié −0,009 (−0,031 à +0,012). Aucun gain, modèle promu, accès à la réserve ni reprise de la collecte. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.arcbend_h1 --out out/h1-361`.
