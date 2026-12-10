# H1-981 · La double parité ordonnée ne bat pas CUT

Sur **43 800 origines** H+1, 22 776 fenêtres ferment quand les marges des bits corps/volume sont paires mais les deux comptes d’ordres croisés impairs. Le bras primaire donne **55,650 %** contre **55,714 %** CUT, écart −0,065 point (IC mensuel [−0,188 ; +0,052]). TRAIN long : co-occurrences impaires 55,631 %, simple marge paire 55,611 %, paquet sans frontière 55,624 %, volume retardé 55,637 %. TRAIN récent : 55,646 % pour le bras primaire. Les alternatives ferment avec des densités différentes ; aucune n’améliore CUT.

Fixture à histogramme identique mais parité ordonnée distincte, identité d’alias vérifiée pour tous les préfixes, source H1 épinglée, 35 044 / 17 524 heures TRAIN et replays privés identiques, réserve fermée. Une grammaire canonique ajoutée.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/dualparity_h1_981.py /tmp/dualparity981`.
