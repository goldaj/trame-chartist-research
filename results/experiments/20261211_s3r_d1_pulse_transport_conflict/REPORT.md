# D1-1045 — Conflit de transport des impulsions

Précontrôle UTC, fixture et deux relectures identiques. **1 216 clôtures** sur 1 826 origines, **142 fenêtres de douze jours disjointes** ; TRAIN 885/104.

Le correctif global donne **54,275 %** contre **54,521 % TWIN**, écart −0,246 point (IC apparié [−1,351 ; +0,895]). Champs masqués ou durée seule donnent exactement le même score global. En ajustant et appliquant uniquement aux clôtures, le candidat fait **54,156 %**, durée seule 54,113 %, histogramme seul **54,393 %**. Le Brier du routeur est légèrement meilleur que TWIN, mais ni la direction ni la valeur des champs n’est démontrée. TRAIN avec 2012 (global) : 54,469 %, toujours sous TWIN. Même canon que H1-1145.

Rejeu : `PYTHONPATH=. python research/token_grammar/pulse_transport_conflict_d1_1045.py /tmp/trame-d1-1045`. Sorties individuelles privées ; réserve fermée.
