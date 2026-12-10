# H1-1042 — faux palindrome sans paire aveugle

Module 77 : **55,684 %** contre **55,714 % CUT**, **55,692 %** pour le module 35 sans restriction et **55,701 %** pour le témoin modulo 35 limité aux origines de clôture 77. Il ne reste que 5 098 fermetures contre 10 243, dont 2 185 communes. Écart vs CUT −0,030 point, IC mensuel 95 % [−0,163 ; +0,104] point. Avec le TRAIN court, module 77 55,719 % mais **55,721 % pour la durée seule**. La suppression des paires forcées ne démontre aucun gain. La géométrie des autres collisions change elle aussi ; ce n’est pas un contrôle isolant seulement ces alias.

Même famille, 43 800 origines, même filtre de volume. [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/daf7ed660674514b8ba5f7a3a90c683901e557bb), deux sorties identiques. Réserve fermée. Commande : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/revmirror77_h1_1042.py /tmp/trame-h1042`.
