# D1-945 — même capacité de seuils à J+1

**54,826 %** pour la grille uniforme, **54,910 %** pour les médiants, **54,859 %** pour le témoin médiants sur le masque uniforme, **54,521 %** TWIN. 710 coupes uniformes contre 702 en médiants, dont 697 communes. Écart uniforme contre TWIN +0,305 point avec IC mensuel 95 % [−1,171 ; +1,842] points. Le témoin durée seul entraîné sur le TRAIN court obtient 55,054 %, sans confirmation. Ce contrôle ne met pas en évidence un gain stable de la géométrie des fractions ; le port conserve la même famille.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/0b8876d78a605010e2dcfad5866c3c5ce01289cd), même cohorte 1 826, garde UTC/DST et deux replays exacts. Aucune réserve. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/rationalgrid_d1_945.py /tmp/trame-d945`.
