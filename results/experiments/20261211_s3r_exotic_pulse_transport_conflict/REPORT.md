# H1-1145 — Conflit de transport des impulsions

Fixture 2 424/4 096 et deux relectures CPU identiques. **30 038 clôtures** sur 43 800 origines, mais **3 327 fenêtres de douze heures disjointes** ; TRAIN 22 579/2 592.

Ajustement global : **55,640 %** contre **55,714 % CUT** (IC apparié [−0,153 ; +0,012] point), exactement identique après masquage du déplacement et avec la durée seule. Le correctif appris et appliqué uniquement aux clôtures remonte à **55,678 %** ; sur ces mêmes cas, la durée seule donne **55,676 %**, l’histogramme seul **55,681 %**. Le nouveau découpage ne dépasse pas la référence et les champs n’améliorent pas la lecture simple à support identique. Brier du routeur 0,245645, légèrement moins bon que CUT. TRAIN avec 2012 (global) : 55,351 %. Réserve fermée.

Rejeu : `PYTHONPATH=. python research/token_grammar/pulse_transport_conflict_h1_1145.py /tmp/trame-h1-1145`. Sorties individuelles privées.
