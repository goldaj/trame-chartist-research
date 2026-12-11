# H1-1133 — Une suppression survivante

Deux relectures identiques. **700 clôtures** sur 43 800 origines, contre 480 pour la stricte, dont 194 communes. Mais seulement **383 fenêtres de neuf heures disjointes**, contre 385 pour la stricte. TRAIN : 341 motifs, 206 fenêtres disjointes.

Précision équilibrée **55,712561 %** contre **55,714272 %** CUT (IC apparié [−0,0792 ; +0,0699] point), **55,714910 %** pour la stricte. Même score que la durée seule et l’indice masqué (IC [0 ; 0]). Brier 0,245644 contre 0,245642 CUT ; l’ajout de 2012 abaisse à 55,525 %. Multiplier les fermetures ne donne ici ni plus de fenêtres disjointes ni un gain de direction. Abandonner les petites variantes de cette famille et changer de découpage.

Rejeu : `PYTHONPATH=. python research/token_grammar/squarefragile_survivor_h1_1133.py /tmp/trame-h1-1133` ; deux relectures CPU mono-fil, sorties individuelles privées, réserve fermée.
