# H1-367 MISALIGN — désaccord de position selon la taille de la bougie

[Protocole](../../../research/s3r_exotic/PROTOCOL_367_MISALIGN.md) · [Code](../../../research/token_grammar/misalign_h1.py) · [Mesures](metrics.json)

Sur 43 800 origines, H1 seule **55,622 %**, H4 roulante seule **55,684 %**, 24h roulantes seules **55,646 %**, empilement **55,494 %**, interactions de désaccord **55,479 %**, témoin retardé **55,485 %**, CUT **55,714 %**. 827 décisions changées pour les interactions ; écart de −0,235 point sur CUT (IC95 de −0,364 à −0,114), mais −0,015 face à l'empilement (IC95 −0,053 à +0,022). L'empilement plus que les deux champs supplémentaires explique le recul nominal de cet essai. Brier légèrement meilleur, mais le témoin retardé fait encore mieux sur cette métrique ; aucun candidat retenu.

Fixtures de position, échelle, coupure, trou et futur ; deux relectures identiques. Aucune réserve ni action de marché. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.misalign_h1 --out out/h1-367`.
