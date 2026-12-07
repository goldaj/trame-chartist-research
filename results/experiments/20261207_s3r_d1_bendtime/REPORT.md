# D1-267 BENDTIME — lire la même silhouette à vitesse variable

[Protocole](../../../research/s3r_d1/PROTOCOL_267_BENDTIME.md) · [Code](../../../research/token_grammar/bendtime_d1.py) · [Mesures](metrics.json)

Distance à quatre silhouettes simples après normalisation de la trajectoire horaire. La bande de décalage identifie la marche artificielle décalée de trois pas ; le témoin à cadence fixe ne l’identifie pas parfaitement. Témoins à même dimension et ordre des blocs perturbé. Deux relectures identiques.

1 826 origines : **53,834 %** contre **54,521 % TWIN**, 53,842 % en cadence fixe, 53,868 % avec les blocs centraux intervertis. 95 décisions modifiées. Delta contre TWIN −0,687 point (IC95 −1,781 à +0,431), contre cadence fixe −0,008 (−0,351 à +0,332). La flexibilité temporelle n’apporte pas un gain démontré. Réserve fermée, pas de tuning ni promotion.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.bendtime_d1 --out out/d1-267`.
