# H1-1140 — Compromis strict à frontière inchangée

Fixture de 738 cas reproduite ; deux relectures CPU identiques. **19 703 clôtures** inchangées sur 43 800 origines, **1 255** contiennent un compromis strict (6,37 %). Nombre de fenêtres disjointes inchangé (3 843).

Précision équilibrée **55,716366 %** contre **55,714272 % CUT**, soit +0,00209 point (IC apparié [−0,0754 ; +0,0750] point). Avec champ masqué ou ancien déplacement : **55,717822 %** dans les deux cas. Brier 0,245641 contre 0,245642 CUT ; écart trop petit pour changer le verdict. TRAIN avec 2012 abaisse à 55,529 %. Le compromis est structurellement distinct mais sans avantage de direction démontré. Variante de champ et non nouveau canon ; changer de famille après port J+1.

Rejeu : `PYTHONPATH=. python research/token_grammar/minimax_bridge_h1_1140.py /tmp/trame-h1-1140`. Sorties individuelles privées ; réserve fermée.
