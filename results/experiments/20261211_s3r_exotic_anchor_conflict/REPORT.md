# H1-1138 — Conflit des ancres optimales

Fixture conforme (282/1 024 fenêtres abstraites), après correction d’un attendu : les deux ancres de `0000010011` n’ont aucune position en commun, donc deux déplacements et non un. La première exécution s’est arrêtée avant marché. Deux relectures CPU identiques avec la [version corrigée](../../../research/token_grammar/anchor_conflict_h1_1138_v2.py).

**14 361 clôtures** sur 43 800 origines, **2 966 fenêtres de dix heures disjointes** ; TRAIN 10 433/2 248. Le témoin égalité de coûts sans conflit ferme 42 501 fois. Précision équilibrée **55,703 %**, identique à durée seule, **55,703 %** masque et **55,714 % CUT** (IC apparié [−0,105 ; +0,088] point). Le flux retardé fait **55,725 % brut**, sans preuve que ce léger écart soit robuste et avec un Brier un peu moins bon que CUT. Brier candidat 0,245632 vs 0,245642 ; TRAIN avec 2012 abaisse la précision à 55,284 %. Aucune preuve d’amélioration attribuable au conflit.

Rejeu : `PYTHONPATH=. python research/token_grammar/anchor_conflict_h1_1138_v2.py /tmp/trame-h1-1138` ; sorties individuelles privées, réserve fermée.
