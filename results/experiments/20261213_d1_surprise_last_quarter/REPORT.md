# D1 : le dernier quart bat son témoin, pas TWIN

[Protocole avant essai](PROTOCOL.md) · [Code](check.py). Rejeu : préparer archives CUT/TWIN épinglées, `python research/trame_parallel/valid_midnight_marker.py && python check.py`, `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Une variable temporaire de signe H1 masquait le vecteur cible D1 et a arrêté la première exécution avant score ; renommée sans changement de règle ni de protocole. Précontrôle UTC, conservation du Brier H1, conservation des deux descripteurs initiaux et mutation des labels D1 de score vérifiés.

| Bras sur 1 826 jours (1 704 ajustables) | Direction équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Pilote initial, moyennes et surprises de seconde moitié | 53,512 % | 0,247943 | 59 / 78 |
| + masse des surprises dans le vrai dernier quart | 54,122 % | 0,247949 | 79 / 86 |
| + dernier quart témoin | 53,198 % | 0,247997 | 56 / 81 |

Le témoin change le champ sur **1 055 origines** sans modifier les descripteurs initiaux. Réel − témoin : **+0,924 pt** (IC95 mensuel [ +0,126 ; +1,737 ], non corrigé). Réel − pilote initial **+0,610 pt** [−0,294 ; +1,468], réel − TWIN **−0,398 pt** [−1,819 ; +1,015]. Le contraste sur l'emplacement est instructif pour ce témoin, mais il n'établit pas même une amélioration par rapport à l'ablation ni un progrès H1→D1. Aucun réglage d'autres quarts sur ces années, aucune promotion. Réserve fermée.