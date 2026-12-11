# H1-1268 · Une seule lettre ancienne gouverne l’avantage séquentiel

[Protocole avant ajustement](PROTOCOL.md), deux relectures aux mesures identiques. 8 397 fermetures sur 43 800 origines, dont 3 466 blocs gloutons disjoints. Toute inversion donne 12 601 fermetures ; toute victoire d'ordre 1 sur ordre 0 en donne 39 858. Cette victoire porte sur une lettre déjà connue à l'instant de coupure, pas sur la direction future.

Précision équilibrée **55,704 %** contre **55,714 %** CUT, −0,0107 pp, IC apparié mensuel exploratoire [−0,099 ; +0,078] pp ; Brier 0,24564103 contre 0,24564200. Sur les mêmes clôtures, ignorer le numéro du pivot donne 55,710 % sur la cohorte complète contre 55,704 % pour le token. Correction sur le masque : 55,696 % pour le token, 55,732 % pour la durée seule. Aucun signal confirmé ; pas de réserve lue.

[Code](../../../research/token_grammar/prequential_delete_hinge_h1_1268.py) · [Mesures](metrics.json).