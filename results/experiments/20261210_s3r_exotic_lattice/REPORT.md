# H1-956 · LATTICEGATE
Le mot se ferme quand le PGCD des aires orientées absolues issues du corps et des mèches vaut 1. **35 439 fenêtres sur 43 800** ferment. Dans 11 764 d'entre elles, la première aire unitaire vient plus tard ou n'arrive pas du tout. Le mécanisme se distingue donc bien de son raccourci par paire, et pas uniquement sur les [exemples synthétiques](../20261210_gram_latticegate/REPORT.md).

Avec l’entraînement long, le score atteint **55,754 %** contre **55,714 % CUT** : +0,040 point, IC [−0,018 ; +0,098], 173 directions modifiées. Brier 0,24563701 contre 0,24564200 (plus bas = meilleur). L’aire unitaire et LATTICEGATE atteignent 55,712 % et 55,691 % en limitant les corrections aux 28 963 fermetures communes. La grille fixe atteint 55,746 % en long et 55,775 % en court. La frontière est différente et a une bonne couverture, mais ce pilote n'établit pas d'amélioration.

Source Bitstamp épinglée, réserve fermée, deux répétitions identiques. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/lattice_h1_956.py /tmp/lattice956`.
