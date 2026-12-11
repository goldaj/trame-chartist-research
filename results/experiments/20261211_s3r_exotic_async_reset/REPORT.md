# H1-1134 — Double remise à zéro différée

Deux relectures CPU identiques. 43 800 origines, **15 232 clôtures** en excluant les délais de deux pas, contre 18 718 sans filtre. 2 192 fenêtres de 12 h disjointes en MONITOR et 1 631 en TRAIN principal.

Précision équilibrée **55,634 %** contre **55,714 % CUT** (écart −0,0800 point, IC apparié [−0,1565 ; −0,0015] point). Indice/état masqués : 55,639 % ; durée seule : 55,635 % ; durée du double arrêt sans filtre : 55,649 %. L’écart de ce candidat au masque n’est pas établi. Brier 0,245639 contre 0,245642 ; cette faible amélioration probabiliste ne correspond pas à un gain de direction. TRAIN avec 2012 : 55,455 %. Aucun seuil atteint.

Rejeu : `PYTHONPATH=. python research/token_grammar/async_reset_h1_1134.py /tmp/trame-h1-1134` ; sorties individuelles privées, réserve fermée.
