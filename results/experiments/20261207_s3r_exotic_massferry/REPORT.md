# H1-359 MASSFERRY — transport prix-volume sur H1

[Protocole](../../../research/s3r_exotic/PROTOCOL_359_MASSFERRY.md) · [Code](../../../research/token_grammar/massferry_h1.py) · [Mesures](metrics.json)

Transfert sans réglage de D1-276. Quatre rapports de transport temporel sur 24 H1 closes. Les fixtures et deux relectures sont identiques. 43 800 origines : **55,669 %** contre **55,714 % CUT**, 55,675 % au volume uniforme, 55,668 % au volume permuté. 112 décisions changent. Delta contre CUT −0,046 point (IC95 −0,089 à 0,000), contre permutation +0,001 (−0,040 à +0,040). Aucun gain, modèle promu, accès à la réserve ni reprise de la collecte close. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.massferry_h1 --out out/h1-359`.
