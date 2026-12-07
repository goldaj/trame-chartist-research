# H1-360 BENDTIME — transfert des silhouettes élastiques à l’heure suivante

[Protocole](../../../research/s3r_exotic/PROTOCOL_360_BENDTIME.md) · [Code](../../../research/token_grammar/bendtime_h1.py) · [Mesures](metrics.json)

Transfert sans réglage de D1-267, 24 H1 closes. 43 800 origines : **55,551 %** contre **55,714 % CUT**, 55,622 % au témoin à cadence fixe et 55,586 % après permutation des deux blocs centraux. 1 279 décisions changées. Delta contre CUT −0,163 point (IC95 −0,331 à −0,001), contre cadence fixe −0,071 (−0,118 à −0,032). Aucun gain, modèle promu, accès à la réserve ni ouverture d’un nouvel essai. Deux relectures identiques. Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.bendtime_h1 --out out/h1-360`.
