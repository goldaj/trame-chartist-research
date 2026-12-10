# H1-961 · LOOP-ERASE : couper sur les retours du chemin
Un retour à un niveau cumulé encore présent dans la pile clôt le détour et raccourcit le squelette. Un détour +1,+1,−2 s'efface d'un coup, contrairement à l'annulation d'inverses adjacents. La lecture du préfixe reste inchangée par un ajout à droite. Deux marches de même histogramme donnent des lectures différentes dans le test synthétique.

Sur **43 800 origines** à couverture complète, **55,667 %** contre **55,714 % CUT**, soit −0,048 point (IC mensuel [−0,137 ; +0,040] point), avec 344 décisions modifiées. L'ordre inversé donne 55,701 %, le témoin histogramme 55,719 % ; ni la frontière ni la fenêtre d'apprentissage raccourcie ne montrent d'amélioration. Brier 0,245634 contre 0,245642 ; différence exploratoire.

Deux rejouages identiques, coupe à t−3 h, 35 044 heures TRAIN longues et 17 524 courtes, aucune ouverture de la réserve. Rejouer depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/looperase_h1_961.py /tmp/looperase961`.
