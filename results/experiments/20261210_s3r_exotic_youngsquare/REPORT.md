# H1-967 · Couper lorsque l'ordre des lettres forme un carré
Les lettres sont rangées au fil des bougies. Lorsqu'une lettre en repousse une plus grande vers la ligne suivante, la forme change. La frontière se ferme quand la deuxième ligne a deux cases, et non au simple crochet. Deux mots de mêmes lettres donnent un crochet ou un carré dans la fixture ; l'allongement du mot ne déplace pas les anciennes frontières.

Sur **39 498 origines avec fermeture** parmi 43 800, la tête primaire donne **55,699 %**, contre **55,714 % CUT** (−0,015 point, IC mensuel [−0,097 ; +0,063]), avec 443 décisions changées. Le crochet donne 55,677 %, le résumé sans temps de coupe 55,694 %. Le témoin à l'ordre inversé et entraînement court atteint 55,771 % en brut ; c'est un témoin exploratoire, pas un gain de la frontière primaire. Deux replays identiques, réserve fermée et aucune sortie par cas.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/youngsquare_h1_967.py /tmp/youngsquare967`.
