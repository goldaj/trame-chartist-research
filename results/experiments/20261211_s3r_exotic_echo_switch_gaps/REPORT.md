# H1-1131 — Trous de dates de bascule d’écho

Deux relectures identiques, 43 800 origines, **4 268 clôtures inchangées** dont 787 avec trou (18,44 %). Le score de direction est **55,662 %** contre 55,714 % CUT et 55,664 % pour l’intervalle d’origine. La largeur sans les trous donne exactement la même précision équilibrée ; IC apparié [0 ; 0] pour cette comparaison, et [−0,129 ; +0,029] point contre CUT. Le Brier des trous (0,24563740) ne fait pas mieux que celui de la largeur (0,24563737). L’existence d’un trou est une propriété géométrique mesurable, sans gain de direction établi. La frontière, le sens et le vocabulaire de base n’ayant pas changé, ce contrôle n’ajoute pas de grammaire canonique. Réserve fermée.

Rejouer depuis la racine : `PYTHONPATH=. python research/token_grammar/echo_switch_gaps_h1_1131.py /tmp/trame-h1-1131`. Deux relectures en CPU mono-fil, métriques et sorties privées identiques.
