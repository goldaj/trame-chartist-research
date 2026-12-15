# GRAM — Inclure la vraie réponse dans le seuil gonfle artificiellement le score de token

Tous les 2 187 mots, 15 309 prévisions simulées. L'histogramme et sa règle restent les mêmes ; seul le moment du choix du seuil varie.

| Seuil | Part des tokens 1 | Succès brut du décodeur |
|---|---:|---:|
| Fixe | 33,33 % | 62,23 % |
| Trois valeurs passées, connu avant la prévision | 33,33 % | 59,08 % |
| Trois valeurs incluant la réponse (invalide) | 21,16 % | 74,68 % |

Le changement illégitime transforme **1 863 tokens 1 en 0**, dont 1 718 gardent la même prédiction produite. Par exemple, après 1 puis 4, la question est « supérieure à 2 ? ». Lorsque le prochain volume vaut 4, la réponse est 1. Si on réévalue d'abord la médiane en incluant le dernier 4, la question devient « supérieure à 4 ? », et la réponse devient 0. Le score supérieur est un changement de question, pas un apprentissage. Même le décodeur constant 0 passe de 66,67 % à 78,84 % lorsque la cible change.

Un vocabulaire dynamique est compatible avec la boucle si la version du seuil est gelée à la prévision, et si la réponse n'est ajoutée qu'après la notation. Les trois seuils produisent des cibles différentes : ne pas comparer leur exactitude brute comme un gain de marché. Invariance causale vérifiée pour le seuil valide. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
