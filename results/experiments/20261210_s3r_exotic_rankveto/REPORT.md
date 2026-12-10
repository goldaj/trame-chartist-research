# H1-952 · RANKVETO
Le signe du mouvement entre les extrémités est contredit par la majorité des paires ordonnées, même après retrait d'une observation intérieure. L'exemple [0,5,4,3,2,1] ferme au sixième point ; sans garde, il ferme au cinquième. Le calcul incrémental retrouve l'oracle exhaustif de suppression sur 512 blocs synthétiques (y compris les égalités).

Sur 43 800 origines, la garde donne **4 952 fermetures** contre **12 288** sans garde. Avec 73 décisions différentes, le candidat à entraînement long atteint **55,716 %** contre **55,714 % CUT** (IC de l’écart [−0,030 ; +0,036] point), Brier 0,24564302 contre 0,24564200 (plus bas = meilleur). Sans garde : 55,686 % ; durée seule 55,712 % ; réordonnancement intérieur 55,685 %. Le témoin à grille fixe atteint 55,767 % (non confirmatoire) : rien n'établit que cette frontière aide la direction.

Données Bitstamp épinglées, aucun accès à la réserve. Deux répétitions identiques. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/rankveto_h1_952.py /tmp/rankveto952`.
