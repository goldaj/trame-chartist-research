# H1-364 SEAM — la couture minute

[Protocole](../../../research/s3r_exotic/PROTOCOL_364_SEAM.md) · [Code](../../../research/token_grammar/seam_h1.py) · [Mesures](metrics.json)

25 M1 appariées, jusqu’à t−2 min, 79,87 % de coutures non nulles. Deux relectures identiques. 43 800 origines : **55,713 %** contre **55,714 % CUT**, 55,621 % au corps et 55,701 % à la permutation. 233 décisions changent. La couture bat le seul témoin de corps de +0,091 point, mais pas de gain attribué face au repère ou à la permutation (IC95 de −0,050 à +0,074 point pour cette dernière). Brier légèrement dégradé vs CUT. Aucun fit sur réserve ni promotion. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.seam_h1 --out out/h1-364`.
