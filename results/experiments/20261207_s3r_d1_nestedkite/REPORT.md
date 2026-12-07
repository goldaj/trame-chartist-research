# D1-238 NESTEDKITE : 64 triplets ne battent pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_238_NESTEDKITE.md) gelé à `2f88d3f43325246b979968ec59d1ba28195ae95c` ; même alphabet à quatre états que KITE, 64 fréquences lissées (22 triplets par jour) contre 16 paires. KITE reproduit bit à bit ; 1 826 jours Bitstamp 2017–21 ; mêmes plis que TWIN et embargo 20 jours.

Le candidat donne **54,360 %**, contre **54,521 %** pour TWIN, **54,063 %** pour les paires et **54,571 %** pour la permutation par parité. Trois décisions changées pour le candidat, une pour la permutation. IC95 % apparié vs TWIN [−0,356 ; 0,000] point ; aucune année strictement gagnée. Brier 0,247738 contre 0,247736. Quadrupler le nombre de cases sur la même journée disperse les fréquences ; l'amélioration brute par rapport aux paires ne démontre pas un gain face à la référence.

`python -m research.s3r_d1.nestedkite_d1_238 --out daily238` ; deux replays CPU identiques. Fixtures paires identiques à triplets distincts, échelle, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
