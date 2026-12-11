# D1-1039 — Trois clauses, total et pire pic en conflit

Précontrôle UTC, fixture et deux relectures identiques. **932 clôtures** sur 1 826 origines, **170 fenêtres de neuf jours disjointes** ; TRAIN 724/128.

Précision équilibrée **53,597 %** contre **54,521 % TWIN**, écart −0,923 point (IC apparié [−2,426 ; +0,549]). Masquer le déplacement fait 53,665 %, durée seule 53,487 %, histogramme et premier accord 53,835 %. Le flux retardé monte à 54,436 %, mieux calibré (Brier 0,247546 contre 0,247736 TWIN) mais sans dépasser TWIN en direction. TRAIN avec 2012 : 53,843 %. Ni ajout canonique (H1-1139), ni gain de direction.

Rejeu : `PYTHONPATH=. python research/token_grammar/minimax_clauses_d1_1039.py /tmp/trame-d1-1039`. Sorties individuelles privées ; réserve fermée.
