# D1-1031 — Trous de dates de bascule d’écho

Précontrôle UTC réussi (jour ordinaire et deux changements d’heure ; rejet des fenêtres incomplètes, aucun futur). Deux relectures identiques, 1 826 origines MONITOR, **154 clôtures inchangées**, dont **34 avec trou** (22,08 %).

Précision équilibrée : **54,173 %** avec trous, identique à la largeur seule et au sens seul, contre **54,063 %** pour l’intervalle d’origine, **53,978 %** pour la durée et **54,521 %** pour TWIN (IC apparié contre TWIN [-1,519 ; 0,755] points). Brier 0,247774 contre 0,247736 TWIN. Aucun gain du champ sur l’ablation à frontière fixe, et aucun avantage établi sur TWIN. Dernier essai de cette famille pour la rotation ; pas de nouvelle grammaire canonique. Réserve fermée.

Rejouer : `PYTHONPATH=. python research/token_grammar/echo_switch_gaps_d1_1031.py /tmp/trame-d1-1031`. Sorties individuelles privées.
