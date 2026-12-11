# H1-1139 — Trois clauses, total et pire pic en conflit

Fixture reproduite (9 300/19 683 mots, contrôle d’inversion et même histogramme). Deux relectures CPU identiques. **19 703 clôtures** sur 43 800 origines, **3 843 fenêtres de neuf heures disjointes** ; TRAIN 16 790/3 151.

Précision équilibrée **55,717822 %** contre **55,714272 % CUT**, soit +0,00355 point (IC apparié [−0,071 ; +0,075] point). Exactement même score en masquant le déplacement des coupes, 55,715 % avec durée seule. Le témoin premier accord ferme à six partout et reproduit le score de l’histogramme. Brier de 0,245642 à l’arrondi, sans amélioration vs CUT. TRAIN avec 2012 : 55,543 %. Aucun gain robuste ni valeur marginale du déplacement.

Rejeu : `PYTHONPATH=. python research/token_grammar/minimax_clauses_h1_1139.py /tmp/trame-h1-1139`. Sorties individuelles privées ; réserve fermée.
