# VALID · Prévoir l’amplitude ne suffit pas à reconnaître les erreurs réparables

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). Les deux archives ont été appariées par date cible, étiquette, seuil et probabilité TWIN. **394 désaccords** du pool historique : 168 erreurs TWIN potentiellement réparables, 226 bonnes réponses potentiellement perdues. Comparaison à mois UTC et direction de TWIN identiques : **569 paires**, 54 strates mixtes.

| Risque utilisé comme score de réparation | AUC brute | AUC à contexte identique | Réparations / dégradations au seuil TRAIN gelé | Masse corrigée / perdue |
|---|---:|---:|---:|---:|
| Activité sur 7/20 jours + amplitude intrajournalière | 47,87 % | 51,32 % | 37 / 59 | 1,975 / 3,322 pts |
| Dernier rendement absolu | 53,50 % | 49,91 % | 45 / 51 | 2,416 / 2,898 pts |
| Calendrier seul | 54,77 % | 53,25 % | 47 / 51 | 2,560 / 2,814 pts |

Le modèle à cinq champs reproduit son AUC d'amplitude à **64,73 %** sur toutes les dates, mais ne sépare clairement pas les inversions utiles des nuisibles dans le même contexte. Inverser le rang donne **48,68 %** d'AUC conditionnelle, donc la petite inversion brute n'est pas une solution. Aux seuils gelés, aucun des trois ne propose un sous-ensemble à masse corrigée supérieure à la masse abîmée. Pas de nouvelle règle ni d'optimisation ; ce panel historique n’établit pas l’absence universelle d’effet. Réserve fermée et aucun cas publié.
