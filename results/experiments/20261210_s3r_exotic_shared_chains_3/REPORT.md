# H1-1079 · CHAÎNES À TROIS RANGS
**37 890/43 800 origines** ferment à l’excès conjoint, contre 42 749 dès que la largeur commune atteint trois ; ces frontières ne sont plus équivalentes. Le contrôle par permutation des volumes ferme 38 818 fois et conserve son histogramme à chaque préfixe. L’algorithme tronqué concorde avec l’exhaustif sur les 6 561 mots synthétiques de quatre positions ; préfixes inchangés quand on ajoute un suffixe.

TRAIN 2013–16 : 55,641 % complet, 55,668 % largeur seule, 55,674 % durée seule, 55,658 % permutation à même frontière, **55,714 % CUT**. Face à CUT : −0,073 point, IC mensuel 95 % [−0,155 ; +0,010]. Le complet donne 55,690 % sur 2015–16 et 55,682 % sur 2012–16. Deux rejeux identiques. La distinction formelle des frontières n’apporte pas de gain. C’est une variante d’alphabet, pas un nouveau mécanisme canonique. Pas de réserve lue ni cas publiés ; prendre une autre famille ensuite.

`PYTHONPATH=. MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python research/token_grammar/sharedchains3_h1_1079.py experiments-local/sharedchains3_h1_1079/a`.
