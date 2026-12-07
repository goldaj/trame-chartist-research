# H1-343 IMPACTRANK — couplage prix–volume, transfert horaire

[Protocole](../../../research/s3r_exotic/PROTOCOL_343_IMPACTRANK.md) · [Code](../../../research/token_grammar/impactrank_h1.py) · [Mesures](metrics.json)

Transfert sans réglage de D1-264, 24 H1 closes. Les deux témoins donnent le même gabarit avec volumes uniformes ou permutés par origine. Cas synthétiques et deux relectures identiques.

Sur 43 800 origines, **55,609 %** contre **55,714 % CUT**, 55,675 % au volume uniforme, 55,684 % au volume permuté. 282 décisions changent. Delta contre CUT −0,105 point (IC95 −0,168 à −0,041), contre permutation −0,074 (−0,157 à +0,015). Brier quasi identique. Aucun gain, pas de réutilisation de la réserve.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.impactrank_h1 --out out/h1-343`.
