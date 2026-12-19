# Un rythme peut garder sa fréquence tout en perdant le temps fort
[Protocole](PROTOCOL.md) · [Code](fixture.js). Dix rotations d'un même motif, cible artificielle : son prochain pas s'il boucle. Toutes ont exactement les mêmes fréquences et la même autocorrélation circulaire à tous les retards. Cela ne permet pas de savoir où on en est dans la boucle.

| Token | Symboles | Meilleur décodage du prochain pas construit |
|---|---:|---:|
| Rythme invariant seul | 1 | 5/10 |
| Rythme invariant + suffixe de 1 | 2 | 8/10 |
| Rythme invariant + suffixe de 2 | 4 | 8/10 |
| Rythme invariant + suffixe de 10 | 10 | 10/10 |

Dans ce cas, le suffixe conserve une partie de la phase. Une grammaire rythmique réelle devrait donc comparer même fréquence avec ou sans repère de phase observé, à budget d'information comparable, et inclure un placebo qui décale le repère sans déplacer les labels. Ce banc ne montre ni périodicité durable ni prévision sur BTC; aucune réserve. Double exécution identique.