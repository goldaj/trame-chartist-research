# D1-910 · BLOC-QUORUM M1

Le quorum total ferme **228/1 826** fenêtres minute et atteint **54,129 %** contre **54,521 % TWIN** (écart −0,391 point, IC apparié mensuel [−1,630 ; +0,848]). En ne comptant que les ordres sortis, 365 fenêtres ferment et le score descend à 54,112 %. La durée seule donne 54,146 % ; le parcours réellement ordonné donne 53,900 %. Pas de gain établi. Les 1 826 dates communes sont toutes couvertes, sans déduire une indépendance de leurs bougies minute.

[Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/7ae65373ed2283e5749f32e13948c72e2bc2b7d3), contrôle UTC sur trois dates et double rejeu à l’identique. Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/blockquorum_d1_910.py /tmp/trame-d910`. Aucun prix ou cas publié, aucune réserve.
