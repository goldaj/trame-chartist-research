# GRAM · La position d’une observation manquante change la certitude du token

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](metrics.json)

Les 46 656 suites de six pas se regroupent en **16 848 mots observés** quand on ne voit que la somme de deux pas. On classe une fermeture comme certaine seulement si chaque trajectoire compatible ferme au même instant observable, avec le même signe. Une fermeture au premier sous-pas inconnu ne peut être rendue visible qu’à la fin du bloc.

| Pas agrégés | Mots ambigus | Fermetures certaines | Mots pouvant fermer ou non |
|---|---:|---:|---:|
| 2 et 3 | 5 831 | 7 | 5 756 |
| 4 et 5 | 1 684 | 1 728 | 1 680 |

La lecture naïve de la somme n’est même possible que pour 7 776 mots dont elle reste dans l’alphabet. Parmi eux elle émet une réponse incompatible avec **toutes** les trajectoires possibles sur 504 mots en début de fenêtre et 115 en fin. Six fermetures naïves précoces sont même émises alors que tous les chemins compatibles refusent. C’est un problème de représentation, pas le score d’une prévision. Pour GLD et BTC : déclarer explicitement l’horizon et les périodes sans observation, ne pas inventer d’ordre des mouvements, et distinguer le token certain d’une clôture suggérée par agrégation. Rejeu `node check.js` ; aucun prix, fit ni réserve.