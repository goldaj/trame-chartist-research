# H1-369 MUFFLE — contractions actives à la minute

[Protocole](../../../research/s3r_exotic/PROTOCOL_369_MUFFLE.md) · [Code](../../../research/token_grammar/muffle_h1.py) · [Mesures](metrics.json)

Sur 43 800 origines, **55,692 %** contre **55,714 % CUT**, **55,660 %** pour les corps seuls et **55,665 %** pour le volume décalé. 94 décisions changent ; l’écart de −0,022 point contre CUT (IC95 de −0,069 à +0,025) ne permet pas de retenir le signal. Le Brier est plus faible pour le témoin décalé. Pas d'ajustement des seuils ni de promotion.

Source M1 épinglée, fixtures de coupure et lacunes, deux relectures identiques. Réserve fermée. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.muffle_h1 --out out/h1-369`.
