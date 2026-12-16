# GEN-ROUTER-0 — premier contrôle synthétique TRAME

[Protocole figé avant calcul](PROTOCOL.md), commit `c6f86a71fd4539268f956f8ee3fbe8024d6b28d4`. [Programme](pilot.mjs) · [Résultats détaillés par graine](results.json). Rejouer avec `node pilot.mjs` (JavaScript standard, sans paquets) ; calcul initial dans l'interpréteur JS du Dot, 16 graines appariées, 96 évaluations uniques par recherche et par monde, mêmes données. Pas de données de marché, pas de réserve lue.

| Monde | Méthode | Développement | Contrôle gelé | Règle injectée choisie |
|---|---|---:|---:|---:|
| Interaction réelle (simulée) | Génétique | 72,88 % | 72,57 % | 9/16 |
| Interaction réelle (simulée) | Aléatoire | 71,72 % | 71,18 % | 4/16 |
| Interaction réelle (simulée) | Expert A | 69,83 % | 70,00 % | 0/16 |
| Interaction réelle (simulée) | Un indice | 70,16 % | 69,79 % | 0/16 |
| Sans signal différentiel | Génétique | 71,85 % | 69,94 % | 0/16 |
| Sans signal différentiel | Aléatoire | 71,66 % | 70,00 % | 0/16 |
| Sans signal différentiel | Expert A | 69,83 % | 70,00 % | 0/16 |
| Sans signal différentiel | Un indice | 71,61 % | 70,34 % | 0/16 |

- **Avec interaction connue**, le génétique retrouve la règle exacte **9/16** fois contre **4/16** pour le hasard. Sur le contrôle : **+1,39 point** en moyenne (8 victoires, 5 défaites, 3 égalités), et +2,57 points face à A. Le témoin à un seul indice ne retrouve pas cette interaction. Ce test indique qu'ici la mutation et le croisement explorent un espace structuré de façon utile ; il n'établit pas une supériorité générale de la méthode.
- **Sans signal différentiel**, la recherche génétique passe de 69,83 % pour A à 71,85 % sur le développement, puis retombe à **69,94 %** sur le contrôle, contre 70,00 % pour le hasard et 70,00 % pour A. Le meilleur score d'optimisation a donc donné une illusion de progrès sur ce monde. Aucun test de significativité n'est revendiqué pour les 16 graines.

**Décision :** garder le génétique comme méthode de recherche de combinaisons, pas comme nouveau signal. Le prochain essai sur données BTC utilisera un petit menu causal figé, des origines identiques, CUT/TWIN et un témoin aléatoire du même espace, au même nombre d'évaluations. Ne retenir un candidat que si l'amélioration résiste à des périodes distinctes et au témoin ; aucun seuil BTC n'a été testé ici.
