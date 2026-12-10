# H1-982 · MESH-RECIPROCAL

Sur 43 800 cibles appariées, **55,619 %** de précision équilibrée contre **55,714 % CUT** et **55,679 % MESH-CONFIRM**. La nouvelle frontière se déclenche 13 664 fois (13 580 pour la répétition directe). La mèche retardée fait 55,634 %, le témoin histogramme 55,616 %. Le Brier baisse de 0,245642 à 0,245589 ; ce n’est pas un gain en direction et il n’a pas été confirmé hors MONITOR. Entraînement long et récent, répétés deux fois à l'identique. Réserve fermée.

Rejouer depuis la racine : `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 python research/token_grammar/meshrecip_h1_982.py /tmp/trame-h982`. Le script génère des cas localement, jamais publiés.
