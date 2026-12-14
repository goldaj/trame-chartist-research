# GRAM · Le token précédent aide seulement s’il informe sur le régime suivant

Fixture synthétique, cible des quatre pas futurs, 25 000 trajectoires TEST indépendantes du TRAIN dans chaque régime. Les bras lisent aux mêmes instants et ne regardent pas le futur ; les seuils fondés sur le bloc courant ne sont disponibles qu’à sa clôture.

| Règle | Échelle persistante entre blocs | Échelles indépendantes |
|---|---:|---:|
| Tertiles fixes | 62,92 % | 62,92 % |
| Échelle du bloc précédent | **64,79 %** | 62,58 % |
| Échelle du bloc courant à clôture | 64,81 % | 64,81 % |
| Échelle passée réassignée (placebo) | 62,44 % | 62,44 % |

Le bénéfice du bloc précédent est concentré dans le régime calme (75,33 % vs 71,96 %), et disparaît quand les échelles sont indépendantes. Les observations courantes et cibles restent appariées entre simulations : seul le lien avec le bloc passé est modifié. Un futur contrôle marché devrait distinguer un changement du régime de volatilité et le changement de direction lui-même, sans apprendre les deux d’après les labels MONITOR. Ce résultat valide le mécanisme construit, **pas** la précision BTC. `node run.js`.
