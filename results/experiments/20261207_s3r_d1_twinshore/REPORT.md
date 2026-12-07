# D1-283 TWINSHORE — les masses de hausse et de baisse dans la journée

[Protocole](../../../research/s3r_d1/PROTOCOL_283_TWINSHORE.md) · [Code](../../../research/token_grammar/twinshore_d1.py) · [Mesures](metrics.json)

Les deux distributions sont séparées puis comparées en quatre rapports : divergence, distance signée des centres, chevauchement et déplacement net. Une fixture à marges égales distingue séparation et alternance. Deux relectures identiques. 1 826 origines : **54,156 %** contre **54,521 % TWIN**, 54,037 % pour marges et 54,809 % pour le témoin à deux blocs centraux intervertis. 111 décisions changées. Écart vs TWIN −0,365 point (IC95 −1,692 à +0,887). Le témoin supérieur en brut ne valide pas le mécanisme ; pas de sélection a posteriori et aucune réserve. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.twinshore_d1 --out out/d1-283`.
