# Un signe nul suffit à briser l'invariant des deux phases

La machine élargie atteint **574 états et 1 722 transitions**. Le plus court contre-exemple au théorème binaire comporte **7 observations** : `-----0+` ; les deux segments appariés votent positifs à leur seconde clôture. L’opposition de signe reste possible dès `-+-+-`. Donc inverser systématiquement une phase pour « corriger » le repère n'est plus équivalent à chercher un consensus quand les zéros comptent.

| Comparaison exhaustive (59 049 mots de longueur 10) | Paires | Signes égaux non nuls | Signes opposés non nuls | Autres |
|---|---:|---:|---:|---:|
| Zéro réel, à l’heure observée | 58 115 | 2 754 (4,74 %) | 36 362 (62,57 %) | 18 999 |
| Zéro supprimé, horloge comprimée | 33 314 | 0 | 18 212 (54,67 %) | 15 102 |

Les deux sémantiques passent 118 098 vérifications au total contre le parseur direct. **Les univers de paires diffèrent**, on n’attribue donc pas l'écart de fréquences à un signal directionnel. Une bougie sans variation ne doit pas être supprimée comme une donnée manquante. Et si on compresse l’axe des événements, il faut garder les horodatages originaux séparément avant toute limite de disponibilité à H+1/J+1.

Rejeu `node reachability.cjs`. Aucun prix, aucun fit ni score.
