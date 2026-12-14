# J+1 — repondérer sur le profil d'activité de 2016 ne suffit pas

Le profil 2016 est estimé **sur TRAIN seulement**. Pondérer les années 2013–16 vers les mêmes classes d'activité réduit la taille effective corrigée des poids de 1 444 à **1 237** jours pour 1 453 jours d'entrée. Exemple : 73 jours de la série étendue dépassent le dernier seuil d'inactivité, aucun en 2016 ; ce compartiment reçoit zéro poids.

| Champs | TRAIN long uniforme | TRAIN long rapproché de 2016 | Brier avant → après |
|---|---:|---:|---:|
| Prix | 52,386 % | 52,034 % | 0,249788 → 0,248722 |
| Prix + deux états plats | 50,103 % | 50,458 % | 0,265159 → 0,262548 |
| TWIN apparié (727 jours) | **56,487 %** | **56,487 %** | — |

Pour les deux états séparés, sept décisions changent, delta **+0,356 point** avec IC95 [−0,299 ; +1,079] point. Ni cela ni le Brier plus bas ne démontrent un transfert de direction. Aligner la distribution marginale d'activité ne rend pas les anciennes relations prix/cible identiques au régime récent. Ne pas pousser plus loin ces seuils sur ce lot. Labels vérifiés contre TWIN, précontrôle UTC (trois fixtures) passé, aucune réserve ni prévision par date publiée.

Reproduction : `python d1_pretraining_mixture_balance.py` depuis la racine des sorties gelées ; code du lecteur pré-2022 inclus.
