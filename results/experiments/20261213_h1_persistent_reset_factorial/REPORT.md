# H+1 · Séparer le capteur de son décodeur : une seule décision

Sur **8 758 h** communes, à poids et transformée TRAIN fixes, passer du reset horaire à la lecture persistante ne change qu’**une seule décision**, qui devient incorrecte, avec l'un ou l'autre entraînement. Les tokens diffèrent sur 15 heures ; ailleurs, les sorties à poids fixes sont identiques. Changer les poids et la transformée TRAIN ensemble sans changer la lecture provoque **36 décisions différentes** (16 réparations et 20 dommages contre l'autre), quel que soit le flux lu. Les 37 différences de la comparaison initiale ne sont donc pas 37 nouvelles lectures.

| Entraînement / lecture | Persistante | Reset horaire |
|---|---:|---:|
| Persistant | 53,323 % | 53,335 % |
| Reset horaire | 53,369 % | 53,381 % |

CUT reste à 53,797 % sur ce lot. La persistance n'apporte ici aucun gain direct à l'heure suivante. Pour une autre représentation, conserver au minimum ce contrôle croisé et le témoin de durée : ne pas créditer une grammaire de changements dus à son réajustement. Les diagonales reproduisent les deux scores d'origine. Deux replays identiques, mêmes données et ventilations, aucun coefficient ni cas exporté ; réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).
