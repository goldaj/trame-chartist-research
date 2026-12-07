# H1-333 TROPICAL — impulsions max-plus et direction de l’heure suivante

[Protocole](../../../research/s3r_exotic/PROTOCOL_333_TROPICAL.md) · [Code](../../../research/token_grammar/tropical_h1.py) · [Mesures](metrics.json)

Sur 43 800 origines, impulsions **55,673 %** contre **55,714 % CUT**, 55,700 % pour les marges et 55,663 % pour le témoin qui réordonne les deux blocs centraux. 226 décisions changées. Écart −0,041 point vs CUT (IC95 −0,098 à +0,016), +0,010 vs témoin réordonné (−0,032 à +0,052). Les marges ont aussi un meilleur Brier que les impulsions. Aucun effet établi de l'ordre des blocs.

Cas artificiel de collision des marges, invariance, causalité et trous vérifiés par les tests partagés. Deux exécutions identiques, y compris les décisions locales. Aucun réglage, promotion de modèle, ou accès à la réserve.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.tropical_h1 --out out/h1-333`.
