# D1-264 IMPACTRANK — quels mouvements concentrent le volume ?

[Protocole](../../../research/s3r_d1/PROTOCOL_264_IMPACTRANK.md) · [Code](../../../research/token_grammar/impactrank_d1.py) · [Mesures](metrics.json)

Quatre rapports sur 24 H1 closes. Les rangs volume/rendement séparent deux appariements opposés de mêmes marges, contrôlés par volumes permutés ou uniformes. Pas de calcul d’impact causal : la même barre fournit prix et volume. Deux exécutions identiques.

1 826 origines : **53,478 %** contre **54,521 % TWIN**, 54,427 % pour volume uniforme, 53,698 % pour volume permuté. 98 décisions modifiées. Delta contre TWIN −1,043 point (IC95 −2,287 à +0,041), contre permutation −0,221 (−1,546 à +0,957). Aucune preuve d’amélioration, pas de promotion ni réserve ouverte.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.impactrank_d1 --out out/d1-264`.
