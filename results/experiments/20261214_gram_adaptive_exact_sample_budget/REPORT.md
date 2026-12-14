# GRAM · Mesurer près du seuil ne remplace pas un préfixe précis

Protocole préalable 20d0025bc5284c34af652fa2b91cafa5b2db9695. **117 649** histoires synthétiques équiprobables de longueur six, seuil ±4, même budget de deux valeurs exactes. Dans le bras adaptatif la décision d’exposer une valeur utilise l'intervalle de son symbole et les seules mesures précédentes ; elle ne lit pas la valeur exacte avant de l’avoir choisie. Le mot reçu garde les positions des valeurs exactes.

| Deux mesures exactes | Rang et signe certifiés (absence comprise) | Signe/absence certifiés | Incertitude résiduelle rang+signe |
|---|---:|---:|---:|
| Deux premières | 16,56 % | 20,79 % | 0,795 bit |
| Deux dernières | 1,33 % | 5,85 % | 1,117 bit |
| Positions 3 et 5 | 4,89 % | 12,25 % | 1,017 bit |
| Proximité du seuil + budget forcé | 6,71 % | 14,83 % | 0,948 bit |

Le déclenchement adaptatif fait mieux que les points dispersés, mais moins bien que protéger le préfixe : le premier pas ne peut jamais atteindre ±4 seul et le déclencheur ne le mesure donc jamais, alors que son incertitude peut déplacer tous les franchissements futurs. Cette règle estime l’urgence du pas présent, pas la valeur de pouvoir lever l’ambiguïté du préfixe. Les résultats décrivent ce jeu synthétique seulement ; ni score BTC ni réserve.
