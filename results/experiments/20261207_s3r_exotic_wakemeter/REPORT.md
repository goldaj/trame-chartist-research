# H1-368 WAKEMETER — biais passager de CUT

[Protocole](../../../research/s3r_exotic/PROTOCOL_368_WAKEMETER.md) · [Code](../../../research/token_grammar/wakemeter_h1.py) · [Mesures](metrics.json)

Sur 43 800 origines, **55,693 %** contre **55,714 % CUT**, **55,685 %** pour les erreurs non signées et **55,731 %** pour le témoin retardé. Le candidat change 94 décisions. Écart −0,022 point contre CUT (IC95 de −0,066 à +0,021). Pas de gain établi du témoin non plus : son avance nominale sur CUT équivaut à environ 0,017 point et il n'était pas la règle candidate. Ce test n'apporte aucune preuve que les résidus récents apportent un signal supplémentaire.

Deux relectures identiques, fixtures de coupure, trou et futur. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.wakemeter_h1 --out out/h1-368`.
