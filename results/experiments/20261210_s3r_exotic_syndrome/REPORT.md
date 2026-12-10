# H1-983 · SYNDROME-LOCK

La première coïncidence de deux empreintes non nulles change la coupe dans suffisamment de mots pour fermer **29 602** fenêtres historiques sur 43 800. Elle atteint **55,607 %** contre **55,714 % CUT** (écart −0,107 point ; IC apparié mensuel 95 % [−0,232 ; +0,023] point). Le nombre de bits à 1 sans ordre fait 55,614 %, le volume retardé 55,622 %, le témoin sans coupe 55,643 %. Aucun ne bat CUT. La fixture montre que le mécanisme utilise bien l’ordre, mais cela ne donne pas une meilleure direction. Réserve fermée ; double rejeu à l’identique.

Rejouer : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/syndrome_h1_983.py /tmp/trame-h983`. Les prédictions par cas restent locales.
