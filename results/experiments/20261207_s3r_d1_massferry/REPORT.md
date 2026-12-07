# D1-276 MASSFERRY — transport temporel prix-volume

[Protocole](../../../research/s3r_d1/PROTOCOL_276_MASSFERRY.md) · [Code](../../../research/token_grammar/massferry_d1.py) · [Mesures](metrics.json)

Le token compare les cumulées horaires de part de volume et de variation, et les centres positifs/négatifs à celui du volume. La fixture déplace une masse de part et d’autre d'un mouvement pour inverser le signe de l’aire. Deux relectures identiques.

1 826 origines : **54,360 %**, contre **54,521 % TWIN**, 54,139 % pour volume uniforme, 54,012 % pour volume permuté. 19 décisions changent. Delta contre TWIN −0,161 point (IC95 −0,554 à +0,247), contre permutation +0,348 (−0,220 à +0,975). Pas d’avantage établi sur les témoins ou la référence, aucun réglage ni réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.massferry_d1 --out out/d1-276`.
