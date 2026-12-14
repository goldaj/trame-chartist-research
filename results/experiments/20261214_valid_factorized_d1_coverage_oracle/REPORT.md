# VALID · Restaurer juillet distingue une marge théorique d'un gain réel

Protocole préalable 8cdecbe3fc3ba4d8c44c68ea942fe596704ea058. Rejeu des experts gelés, 174 dates TRAIN. Les deux empreintes historiques restent identiques. UTC, dernier close disponible t−1h, archive ETH officielle juillet vérifiée, 32 dates supplémentaires, 3 replis TWIN sur le semestre. Réserve 2022–26 fermée.

| Cohorte | TWIN | BTC seul | BTC + ETH | Meilleur choix après observation de la réponse |
|---|---:|---:|---:|---:|
| 148 dates initiales | 58,100 % | 59,324 % | 60,064 % | 85,799 % |
| 32 dates restaurées | 45,142 % | 52,024 % | 46,761 % | 82,996 % |
| 180 dates appariées | 55,183 % | 57,929 % | 57,595 % | 85,045 % |
| 183 dates, repli inclus | 54,809 % | 57,590 % | 57,231 % | 84,193 % |

Sur 183 dates, 27 erreurs de TWIN sont corrigées par les deux experts, 15 uniquement par BTC, 12 uniquement par BTC+ETH. Ces 12 corrections ajoutent 6,609 points au plafond de l'arbitre, pas au score réel. Les 32 nouvelles dates maintiennent un plafond élevé alors que la fusion perd 5,263 points face à BTC seul. Ne pas chercher à reproduire le 60,064 % en éliminant les mois mal couverts.

Bornes 5–95 % appariées, 6 blocs mensuels origine, 4 096 tirages : BTC−TWIN [−4,763 ; +9,896] pp, BTC+ETH−TWIN [−3,669 ; +8,638] pp, BTC+ETH−BTC [−3,973 ; +3,502] pp. Estimation exploratoire, six blocs seulement ; aucune amélioration confirmée. L’arbitre n’a pas de cooldown ni de rythme imposé et n’est pas un algorithme de prévision. Étape utile : un signal distinct qui sépare à l'avance ces réparations des nouvelles erreurs, testé sur une autre fenêtre historique sans retouche de ce lot.
