# H1-1137 — Dispersion à première excursion primitive

Les mots 11101000 et 11100100 ont durée et profondeur identiques, mais écarts de coût quadratique de 26 et 22. Deux relectures CPU identiques. **6 099 clôtures** sur 43 800 origines, dont **2 365 fenêtres de douze heures disjointes** ; TRAIN 4 873/1 894.

Précision équilibrée **55,704 %**, contre **55,714 % CUT** (IC apparié [−0,101 ; +0,075] point), **55,683 %** après retrait de la dispersion, 55,685 % âge FIFO et **55,710 %** pour le retour simple. Le Brier baisse de 0,245642 à 0,245616 ; pas de gain de direction contre CUT, et le TRAIN remontant à 2012 abaisse la précision à 55,379 %. Le champ est non redondant sur fixture, pas une nouvelle règle de segmentation : variante du premier retour, non ajoutée au registre.

Rejeu : `PYTHONPATH=. python research/token_grammar/queue_dispersion_h1_1137.py /tmp/trame-h1-1137`. Sorties individuelles privées ; réserve fermée.
