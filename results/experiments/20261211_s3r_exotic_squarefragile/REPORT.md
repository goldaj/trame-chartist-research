# H1-1132 — Fragilité sous suppression

Deux relectures CPU identiques. 43 800 origines, **480 clôtures**, dont 385 fenêtres de neuf heures peuvent être prises sans chevauchement (231 et 197 en TRAIN principal). 

Précision équilibrée **55,714910 %** contre **55,714272 %** CUT, soit +0,000637 point (IC apparié [−0,0754 ; +0,0724] points). Durée seule, histogramme et décalage ont exactement le même score que le candidat ; l’absence simple de carré fait 55,721 % brut, sans preuve de gain. Brier candidat 0,245644 contre 0,245642 CUT ; l’ajout de 2012 abaisse le candidat à 55,520 %. Aucune valeur prédictive marginale des champs, ni de la nouvelle frontière, établie.

Exécution : `PYTHONPATH=. python research/token_grammar/squarefragile_h1_1132.py /tmp/trame-h1-1132`. Sorties individuelles privées ; réserve fermée.
