# D1-860 · WICKSHIELD : deux retournements qu’une seule lettre ne peut effacer

Le parseur ferme lorsqu’une seule bougie masquée ne peut plus effacer tous les triplets ABA validés par la mèche centrale. Pour des triplets contigus, cela équivaut exactement à deux triplets disjoints : les extrêmes d’une famille d’intervalles se recoupent si et seulement si la famille a un point commun. ABABAB et AABABB ont les mêmes comptes et extrémités, mais seul le premier satisfait la règle sans mèche. Vérifié sur tous les 64 masques de triplets de la fixture.

Sur **1 826 dates** 2017–21 : **314 fermetures (17,20 %)**, après 19,41 h en moyenne dans le jour clos. 234 émissions TRAIN long, 136 court.

| Variante | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| WICKSHIELD, TRAIN long | 54,029 % |
| WICKSHIELD, TRAIN court | 53,622 % |
| Même fermeture, durée seule | 54,393 % |
| Recouvrement autorisé, même test de mèche | 54,410 % |
| Disjonction seule, sans filtre de mèche | 54,537 % |
| Fenêtre fixe | 53,368 % |

Le long change 34 décisions. Δ contre TWIN −0,491 point, IC mensuel apparié [−1,253 ; +0,174] ; Brier 0,247763 contre 0,247736. La disjonction sans mèche ferme 1 073 fois ; le recouvrement avec mèche, 420 fois. Ce contraste n’isole donc pas un effet à couverture égale et ne justifie pas de réoptimiser la règle sur ce lot.

[Protocole avant fit](PROTOCOL.md) · [Code](../../../research/token_grammar/wickshield_d1_860.py) · [Agrégats](metrics.json). Deux lectures identiques, aucune validation indépendante, réserve fermée. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/wickshield_d1_860.py out/wickshield`.
