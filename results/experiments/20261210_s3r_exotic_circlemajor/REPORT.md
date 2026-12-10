# H1-988 · CERCLE-MAJORITÉ

Obtenir au moins deux pivots au même préfixe ferme **3 799** fenêtres sur 43 800, contre **13 203** pour le pivot standard et **103** pour l’unanimité. Permettre aux deux pivots d’arriver à des instants distincts ferme 9 174 fenêtres. La majorité atteint **55,678 %** avec le TRAIN long, contre **55,714 % CUT** (écart −0,037 point, intervalle apparié [−0,119 ; +0,036]). Le TRAIN récent donne **55,741 %**, soit +0,027 point brut ; la durée seule donne 55,736 %, et le test ne constitue pas un gain indépendant. Le triple consensus donne les mêmes scores de direction que le témoin sans coupe aux deux anciennetés. La lecture à axes égaux reproduit H1-987 exactement.

Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/circlemajor_h1_988.py /tmp/trame-h988`. Double rejeu identique et réserve fermée.
