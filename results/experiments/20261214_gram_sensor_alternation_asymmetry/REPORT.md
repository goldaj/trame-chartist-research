# GRAM : le découpage alterné gagne sous les trois changements de pondération

Taux de traversées correctement identifiées sans ambiguïté (temps et sens), avec chaque politique gelée sous l'uniforme :

| Loi | Statique | Alternance | Phase inverse | État précédent |
|---|---:|---:|---:|---:|
| Uniforme | 21,64 % | 25,97 % | 25,97 % | 21,64 % |
| Calme | 7,68 % | 10,65 % | 10,65 % | 7,57 % |
| Dérive positive | 23,31 % | 26,50 % | 29,24 % | 23,21 % |
| Dérive négative | 23,31 % | 29,24 % | 26,50 % | 23,21 % |

La symétrie des phases se rétablit après inversion de la dérive. Cela montre un effet de phase, pas une manière de connaître la prochaine dérive. Le support est intégral, les réallocations suivent les pas sans changer le nombre de symboles ou de lectures exactes. Les non-traversées sont séparées dans les résultats. Ces lois n'introduisent pas de dépendance temporelle, donc le prochain contrôle utile est un régime qui persiste ou change en cours de chemin. Aucun BTC, pas de performance extrapolée. Rejouer `node run.js`.
