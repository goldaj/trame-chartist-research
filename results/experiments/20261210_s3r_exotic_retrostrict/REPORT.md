# H1-974 · RETRO-STRICT : retirer les renvois ambigus n’améliore pas la direction

Quand le mot renversé diffère du mot formé par inversion des signes, le parseur ne ferme plus que **11 098** des **43 800 origines** contre **37 320** pour la règle rétrograde brute. Précision équilibrée **55,624 %** contre **55,714 %** CUT, écart −0,090 point (IC mensuel [−0,201 ; +0,021]). Témoins à TRAIN 2013–16 : rétrograde brut 55,627 %, inversion de signes 55,601 %, première nouveauté 55,641 %, état final seul 55,630 %. Ensemble récent 2015–16 : 55,645 % pour la règle primaire. L’alphabet, la cible et l’horloge ne changent pas.

Le contrôle supprime une collision connue entre deux relations, mais la frontière plus spécifique ne donne pas d’avantage sur ces dates. Fixture ternaire de préfixe, 35 044 / 17 524 heures TRAIN, deux replays privés identiques, aucune prédiction individuelle publiée ni lecture de réserve. Variante du mécanisme D1-885, pas d’ajout au registre.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/retrostrict_h1_974.py /tmp/retrostrict974`.
