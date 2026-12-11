# D1-1036 — Bande de chemins presque optimaux

Précontrôle UTC, stabilité de la fixture à ±0,01 et deux relectures identiques. **392 clôtures**, 164 fenêtres de huit jours disjointes, sur 1 826 origines ; TRAIN principal 284 clôtures et 126 disjointes. La variante à coût exact D1-1035 avait 57 clôtures (47 disjointes) mais ne résistait pas au coût.

Précision équilibrée **53,928 %** contre **54,521 % TWIN**, écart −0,593 point (IC apparié [−1,837 ; +0,595]). Durée 53,784 %, masque 53,716 %, histogramme et témoin de coûts compatibles 53,487 %, flux retardé 53,826 %. Brier du candidat 0,247676 contre 0,247736 TWIN, mais inférieur pour durée/masque. TRAIN avec 2012 : 53,682 %. La stabilité du découpage ne donne pas une meilleure prédiction de direction. Même canon que H1-1136, pas de nouveau décompte. Passer à un autre mécanisme.

Rejeu : `PYTHONPATH=. python research/token_grammar/visible_band_d1_1036.py /tmp/trame-d1-1036`. Sorties individuelles privées ; réserve fermée.
