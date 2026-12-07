# H1-365 TWINSHORE — les masses directionnelles à l’heure

[Protocole](../../../research/s3r_exotic/PROTOCOL_365_TWINSHORE.md) · [Code](../../../research/token_grammar/twinshore_h1.py) · [Mesures](metrics.json)

Sur les 43 800 origines, **55,687 %** contre **55,714 % CUT**, **55,700 %** pour les seules marges et **55,669 %** pour le témoin permuté. 695 décisions modifiées ; écart de −0,027 point contre CUT (IC95 de −0,131 à +0,072). Brier 0,245592 contre 0,245642 ; ne compense pas l’absence de gain directionnel. La séparation temporelle ne bat pas de façon établie les contrôles ; garder CUT. Aucune réserve ni nouvelle source.

Fixture causale et séparation des formes à mêmes marges, deux replays identiques pour mesures et prédictions privées. Commande : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.twinshore_h1 --out out/h1-365`.
