# H1-1039 — retour disjoint d’une bande

Sur **43 800 origines**, le modèle à frontières disjointes atteint **55,577 %** contre **55,714 % CUT**, **55,575 %** pour le retour libre sur le même masque et **55,520 %** pour la durée. Coupes : 42 426 dans les deux règles de bande, 43 587 en ne gardant que les corps. À nombre égal, les instants ou descripteurs peuvent différer : par exemple les décisions contre CUT diffèrent pour 1 646 origines chez le candidat et 1 639 chez le témoin. Différence candidat contre CUT −0,137 point, intervalle apparié mensuel 95 % [−0,307 ; +0,046] point.

Ajouter 2012 étend le TRAIN de 35 044 à **43 801** origines valides, mais le candidat baisse à **55,559 %**, contre **55,660 %** pour le TRAIN court 2015–16. Plus d’ancienneté n’apporte pas de gain dans cette comparaison. Aucun résultat confirmatoire.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/f502d49669e2aa228124318541436fce027e28c0), [preuve constructive](../20261210_gram_band_rebirth/REPORT.md), deux passes identiques. Réserve fermée. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/bandrebirth_h1_1039.py /tmp/trame-h1039`.
