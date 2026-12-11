# H1-1269 · Le lecteur global perd sur trois fenêtres récentes

[Protocole avant ajustement](PROTOCOL.md), deux relectures aux mesures identiques. Dans le code épinglé, le premier lecteur utilise le signe de variation de clôture à clôture (et non direction du corps ouvert/fermé), le second le signe de dominance des mèches. Tous les votes internes utilisent une lettre déjà observée. La règle ferme 1 083 fenêtres sur 43 800 origines, dont 711 blocs gloutons disjoints ; 6 933 fenêtres sans contrainte aux longueurs 3 et 4.

Précision équilibrée **55,732 %** contre **55,714 %** CUT, +0,0177 pp, IC apparié mensuel exploratoire [−0,074 ; +0,108] pp, Brier 0,24564244 vs 0,24564200. Durée seule et durée/marge sans nom du gagnant sont au même score global. Corriger seulement sur le masque : 55,714 % pour le token, la durée et les histogrammes. Aucun gain du contenu séquentiel établi, aucune réserve utilisée.

[Code](../../../research/token_grammar/suffix_expert_reversal_h1_1269.py) · [Mesures](metrics.json).