# Mémoire préquentielle des occasions de réparation D1

**Aucun gain confirmé.** Le meilleur bras récent sur 2020/21 atteint 57,638 % contre 57,362 % LAST-FIX et LAST-ONLINE, soit +2 directions nettes sur 731 jours, borne descriptive −1,760 point. Le témoin à mémoire par direction plus récent fait 56,868 %, par opposition à 55,992 % sur les seize occasions antérieures. L'ordre des occasions ne suffit pas à démontrer leur prédictibilité.

[Protocole](PROTOCOL.md) épinglé à `3b9b0bcb94348a6482c9be90ff34f60ce06c49ec`, [code](run.js), [agrégats](metrics.json). 3 124 fixtures de partition, trois de chronologie, 3 530 couples légaux vérifiés après prédiction. Deux exécutions V8, 10,118 et 10,037 secondes, agrégats identiques. Dans la seconde, assertion de légalité déplacée explicitement après construction des décisions (aucun changement de résultat). Aucun nouveau téléchargement, réserve fermée ; pas de vecteur individuel, de poids ni de prix publié. L'oracle est calculé dans une sortie séparée des décisions causales.

| Causal / oracle | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST-FIX | 44,059 % | 46,932 % | 46,597 % | 44,368 % | 51,005 % | 57,362 % |
| LAST-ONLINE | 43,310 % | 51,026 % | 48,317 % | 50,140 % | 51,005 % | 57,362 % |
| CANDIDATE | 44,739 % | 51,273 % | 46,536 % | 50,535 % | 52,700 % | 56,786 % |
| CUMUL | 42,746 % | 49,698 % | 44,171 % | 50,039 % | 51,271 % | 57,282 % |
| RECENT16 | 42,014 % | 49,359 % | 47,397 % | 51,795 % | 53,149 % | 56,868 % |
| LAG16 | 45,105 % | 51,667 % | 47,489 % | 49,697 % | 50,024 % | 55,992 % |
| ALL16 | 44,341 % | 50,311 % | 46,950 % | 50,988 % | 52,152 % | 57,638 % |
| RECENT16-PREVSTATE | 43,659 % | 49,121 % | 47,735 % | 50,988 % | 51,787 % | 56,341 % |
| ORACLE-CANDIDATE | 57,603 % | 64,826 % | 59,284 % | 63,617 % | 61,958 % | 68,372 % |

### Le bon contraste

Sur 2020/21, l'expert exclusif propose 166 bascules : 81 réparent LAST, 85 dégradent. L'oracle candidat 68,372 % ne connaît pas la réponse seulement pendant TRAIN : il la connaît à chaque origine, donc n'est pas une prévision. CUMUL répare 50 et dégrade 44, mais BA baisse car les erreurs changent de classe. RECENT16 répare 42 et dégrade 43 ; ALL16 répare 42 et dégrade 40, borne −1,760 contre LAST et −1,393 contre CUMUL. Le retard de deux occasions donne 56,341 %. En 2019 RECENT16 atteint 53,149 % contre 51,005 % LAST (+8 directions), mais borne −0,847 et contre LAG16 −0,193. En 2018 le gain par rapport à LAST-FIX résulte en partie du retournement de son orientation en apprentissage en ligne ; le modèle n'améliore pas significativement LAST-ONLINE.

Le dispositif estime distribution et orientation avant de voir la réponse, conserve les erreurs/bonnes prédictions résolues, puis effectue une nouvelle prédiction. Les fenêtres sont disjointes mais réutilisent l'historique croissant : ce n'est pas une validation indépendante. Le seuil 60 % et sa borne restent non atteints. TWIN 56,317 % descriptif seulement, sans vecteurs appariés. **48 évaluations causales (rejeux de témoins inclus), 6 oracles non causaux, un lot.** Ne pas optimiser la longueur de mémoire sur ces mêmes dates.
