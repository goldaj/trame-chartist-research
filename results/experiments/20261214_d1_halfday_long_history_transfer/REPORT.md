# D1 · Trois années de plus n’améliorent pas les trajectoires

Protocole préalable 252a5e17c9e19703cccd826d9d893bb7705f2aac. TRAIN 726→1 822 jours, soit **+151 %**, mêmes 1 095 origines 2019–21. Bitstamp 2014–21, aucune différence de signe avec le benchmark quand il est disponible. La marge de TWIN est retirée des deux modèles pour ne pas fabriquer de valeur avant 2017 ; on ne compare donc pas directement les scores de l’ancien rapport qui l’incluait. Aucune réserve ni valeur unitaire publiée.

| BA à masque identique | TRAIN 2017–18 | TRAIN 2014–18 |
|---|---:|---:|
| TWIN gelé | 55,062 % | 55,062 % |
| Classificateur binaire | 50,417 % | 50,217 % |
| Trajectoire marginalisée | 50,613 % | 49,103 % |

Trajectoire : 189 décisions changent, 83 deviennent correctes et 106 deviennent erronées ; Brier baisse de 0,250620 à 0,250094 mais reste supérieur à 0,247472 TWIN. Delta trajet étendu−initial de −1,511 pp (percentiles mensuels [−3,343 ; +0,344]), trajet étendu−TWIN de −5,959 pp ([−8,599 ; −3,335]). Pas de gain établi par simple volume d'apprentissage ; le test ne permet pas de départager changement de régime, absence de contexte TWIN et pertinence des champs. Aucun hyperparamètre choisi après le score.
