# H1-1045 — 15 seuils uniformes contre 15 seuils rationnels

**55,682 %** pour les seuils uniformes contre **55,701 %** pour les médiants non uniformes, **55,712 %** pour leurs fermetures sur le masque uniforme et **55,714 % CUT**. Les deux règles ont des volumes de coupe comparables : 17 133 uniformes et 16 858 non uniformes, dont **16 813 communes** (97,88 % du masque uniforme). L’intervalle contre CUT est [−0,096 ; +0,030] point. La durée seule du candidat donne 55,693 %. Ni la géométrie des fractions ni celle des seuils uniformes ne bat de façon robuste la référence ; variante d’une même famille.

[Protocole avant fit](https://github.com/goldaj/trame-chartist-research/commit/3f63c931ae5b9dca9b07201362f856bb77cb9691), 43 800 origines, deux replays identiques, réserve fermée. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/rationalgrid_h1_1045.py /tmp/trame-h1045`.
