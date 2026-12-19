# H+1 : corriger toutes les erreurs sur retours nuls ne change presque rien

Comparaison exacte des clôtures Bitstamp BTC/USD successives, sans traverser de trou et en gardant la cible strictement haussière. Les **11 683** signes stricts concordent avec la banque horaire sur toutes les dates ci-dessous.

| Lot | Comparaisons contiguës | Clôtures exactement identiques | Égalités avec volume nul dans l'une des deux heures |
|---|---:|---:|---:|
| 2018 complet, hors raccords | 8 758 | 13 | 0 |
| Quatre mois 2019 | 2 925 | 3 | 0 |

Sur 2019, **2 des 694** fausses hausses prévues par CUT sont des retours nuls, les autres des baisses. Même si on savait d'avance corriger uniquement ces deux erreurs, l'exactitude équilibrée passerait de **57,345 % à 57,412 %**, soit **+0,067 point** sur ce lot. Ce plafond est calculé avec les réponses, pas une règle de prévision. Il ne couvre ni les mouvements proches de zéro ni les effets des données à une autre granularité. Aucun score CUT présenté pour 2018, aucune sortie de la réserve.

**Décision :** garder les égalités dans la classe non-haussière. Ce mécanisme n'offre pas, à lui seul, de marge importante sur le lot 2019. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](aggregate.json). Deux exécutions identiques.
