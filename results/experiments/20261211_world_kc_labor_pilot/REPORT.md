# WORLD — LMCI : premier test prédictif, résultat négatif

> Rectification du 11/12 : les tableaux historiques ci-dessous joignaient LMCI à la clôture cible, pas à l’origine. Ne pas les utiliser comme preuve prévisionnelle. Le [rejeu J+1](../20261211_s3r_d1_lmci_origin_corrected/REPORT.md) corrige l’horloge et reste négatif ; le [rejeu H+1](../20261211_valid_lmci_h1_origin_replay/REPORT.md) confirme aussi le résultat négatif.

Deux relectures identiques. 29 éditions dans TRAIN, 61 sur MONITOR 2017–21 ; mêmes 43 800 origines H+1 et 1 826 J+1 pour tous les bras. La pondération égalise les éditions d’entraînement ; les heures ne deviennent pas autant d’annonces indépendantes.

| Bras | H+1 | J+1 |
|---|---:|---:|
| Référence CUT / TWIN | 55,714 % | 54,521 % |
| Horloge seule | 55,699 % | 53,299 % |
| Horloge + signes | 55,618 % | 52,407 % |
| Horloge + valeurs d’origine | **55,063 %** | **49,385 %** |
| Valeurs retardées de 24 h | 54,997 % | 49,759 % |

Le contenu de l’indicateur dégrade la précision équilibrée de **0,651 point à H+1** (IC 95 % apparié [−0,957 ; −0,341]) et **5,135 points à J+1** ([−7,838 ; −2,491]). Le Brier se dégrade également (0,246333 vs 0,245642 ; 0,271426 vs 0,247736). Le retard d’un jour ne sauve pas ce pilote ; les signes moins volatils ne battent pas non plus les références. Ne pas ajouter ces valeurs telles quelles au token monde de production, et éviter de chercher la meilleure amplitude sur le même MONITOR. Ce résultat porte sur un modèle et une série, pas sur toute la macro, et ne démontre aucun effet causal. Réserve fermée.

Rejouer depuis la racine : `PYTHONPATH=. python research/trame_parallel/world_kc_labor_pilot.py`. Le script de jointure reprend le catalogue vérifié ; pas de prévisions par cas ni de cours publiés.
