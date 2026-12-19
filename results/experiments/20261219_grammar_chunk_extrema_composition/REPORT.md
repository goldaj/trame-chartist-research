# Un token d’excursions se compose sans dépendre des coupes intermédiaires
[Protocole](PROTOCOL.md) · [Test autonome](fixture.js). Sur 729 mots ternaires et 20412 découpages à trois morceaux, les deux parenthésages reproduisent toujours exactement le résumé natif. Inverser les morceaux peut changer le résultat. Les extrema du second morceau sont translatés du cumul du premier ; en cas d'égalité, garder le premier instant.

| Résumé | Symboles distincts | Paires de mots confondues |
|---|---:|---:|
| Longueur, cumul, maximum et minimum | 50 | 10636 |
| Avec premiers instants d'atteinte | 165 | 2598 |

L'intérêt est un **témoin** : si on change seulement les frontières internes et qu'on fusionne ensuite ces résumés, l'entrée finale est identique. Un gain observé avec une autre grammaire doit venir d'une information différente (frontières conservées, ordre de sous-tokens, règle d'arrêt), pas du regroupement seul. Les instants améliorent ici la discrimination de forme ; ils ne sont pas un score directionnel, et il reste des collisions. Utiliser rendements log additifs pour un prix positif ou arithmétique exacte pour les fixtures ; avec du flottant, spécifier les tolérances. Double rejeu identique. Aucun prix ni réserve.