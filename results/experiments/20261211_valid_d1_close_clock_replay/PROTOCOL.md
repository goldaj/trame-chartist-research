# VALID · Rectification des clôtures UTC de cinq ports quotidiens

## Diagnostic reconnu avant rejeu

Le lecteur H1 commun **ajoute une heure à la date d'ouverture** : les timestamps représentent des fins de bougie. Cinq ports de grammaires en flux continus reconstruisaient un jour en prenant les timestamps H1 de minuit à 23 h de ce jour. Pour une bougie fermée à minuit, la série correcte est 01 h à minuit inclus, comptée en arrière. Dans quatre ports, le jour était en plus repéré au début de la plage de 24 h, ce qui élargissait le cutoff t−2 jours jusqu'à 23 h après le cutoff interne prévu. Le cinquième ajoutait un jour au repère mais gardait le groupe de bougies décalé d'une heure. Le précontrôle isolé n'appelait pas l'agrégateur utilisé par ces scripts : son succès ne couvre pas ce défaut.

Ports concernés : [D1-1191](../20261211_s3r_d1_two_token_scheduled_bands/REPORT.md), [D1-1194](../20261211_s3r_d1_deferred_lexicon_availability/REPORT.md), [D1-1195](../20261211_s3r_d1_switch_revisit_escape/REPORT.md), [D1-1198](../20261211_s3r_d1_learned_causal_cut_policy/REPORT.md), [D1-1199](../20261211_s3r_d1_async_world_refresh_barrier/REPORT.md). **Ne pas réutiliser leurs anciens scores comme résultats UTC.** H+1 n'appelle pas l'agrégateur D1 et n'est pas touché par cet écart. Le modèle nominal gelé et les audits Bitfinex utilisent un autre agrégateur, qui construit la journée par vingt-quatre fermetures jusqu'à minuit inclus.

## Rejeu prévu

Conserver anciens fichiers et résultats à titre de traçabilité, vérifier la fixture dans le véritable chemin de production des features. Rejouer sans changer les règles, les seuils, les têtes, la grille ni l'embargo, avec chaque jour indexé à sa clôture correcte. Pour le sélecteur causal, rechoisir uniquement sur ses blocs TRAIN d'origine. Deux replays, documenter les scores corrigés et relier les anciens rapports. Aucune réserve ni promotion.
