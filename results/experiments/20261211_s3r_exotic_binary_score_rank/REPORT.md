# H1-1141 — Désaccord de rang entre trois voix

Fixture reproduite, deux relectures CPU identiques. **4 326 clôtures** sur 43 800 origines, **1 489 fenêtres de quinze heures disjointes** ; TRAIN 3 346 motifs/1 146 disjoints. Sans condition des voix non nulles et différentes : 24 646 clôtures.

Précision équilibrée **55,715836 %** contre **55,714272 % CUT**, soit +0,00156 point (IC apparié [−0,063 ; +0,070]). Même score en masquant les deux champs de distance et de poids. Durée 55,711 %, histogramme 55,715 %, filtre de diversité retiré 55,685 %. Inversion 55,706 %, mais Brier un peu meilleur que le candidat (0,245630 vs 0,245635). TRAIN avec 2012 abaisse la précision à 55,484 %. Pas de gain de direction robuste.

Rejeu : `PYTHONPATH=. python research/token_grammar/binary_score_rank_h1_1141.py /tmp/trame-h1-1141`. Sorties individuelles privées ; réserve fermée.
