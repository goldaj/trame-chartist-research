# VALID · Diversifier deux experts relève l’oracle H+1 sans l’amener à 60 %

8 434 heures TRAIN en 2020, 8 476 heures appariées en 2021. Trois sorties gelées : arbre résiduel prix/volume Bitstamp, centres d’effort M5 Bitstamp, taille relative des transactions spot Binance. L’arbitre de test connaît les réponses, peut commuter à chaque heure puis retombe sur CUT si nécessaire ; le choix de la banque à deux places est fait en 2020.

| Bras | Précision équilibrée 2021 |
|---|---:|
| CUT local | 53,678 % |
| Paire par score individuel, oracle | 55,401 % |
| Paire par couverture, oracle | 56,632 % |
| Trois experts, oracle | 56,895 % |

Le choix sur la couverture retient l’arbre résiduel et la taille des transactions, contre les centres d’effort et la taille au score individuel. Il ajoute **1,232 point** à l’oracle de même taille ; les trois familles ont respectivement 128, 22 et 57 réparations exclusives, et la paire diversifiée couvre 252 erreurs CUT. Sur le placement au-delà du budget de désaccords, 55/512 témoins mois × côté CUT égalent ou dépassent son gain contre CUT ; l’apport n’est pas significatif à 5 % sur ce test. Individuellement aucun expert ne dépasse **53,784 %**. Par conséquent ni le choix du meilleur expert à chaque heure ni l’ajout de la troisième branche ne suffisent à cette cible locale, même en connaissant les réponses. Ce score ne remplace ni le CUT général ni le menu historique large.

Rejouer depuis le corpus pré-2022 avec `PYTHONPATH=. python check.py chemin/volume_rank_trees/check.py chemin/h1_progress_vs_effort/check.py chemin/h1_trade_size_regime/check.py input crossvenue02` en environnement CPU mono-thread. Les trois sources du replay sont épinglées ; aucun prix ou décision individuelle diffusés, réserve fermée.
