# WORLD · Or : à durée égale, le choix des années change davantage le résultat

Sur les **mêmes 756 séances GLD de 2019–2021**, 1 005 séances de 2005–2008 donnent **51,67 %** au modèle simple, contre **47,13 %** avec 1 005 séances de 2015–2018. L'écart est de **+4,54 points** (IC95 % par mois **+0,41 à +8,76**). Sur ce lot, l'échantillon court le plus ancien fait même légèrement mieux que 2 515 séances : **51,67 % contre 51,47 %**. La quantité d'apprentissage ne suffit donc pas à expliquer le résultat initial.

| Apprentissage | Séances | Modèle simple | Grammaire stricte |
|---|---:|---:|---:|
| 2005–2008 | 1 005 | **51,67 %** | **51,96 %** |
| 2011–2014 | 1 005 | 50,54 % | 50,69 % |
| 2005–2014 | 2 515 | 51,47 % | 51,52 % |
| 2015–2018 | 1 005 | 47,13 % | 46,77 % |

La grammaire stricte gagne seulement **0,29 point** sur le modèle simple entraîné aux mêmes dates (différence descriptive). Les intervalles ci-dessus comparent les *périodes d'entraînement* à architecture fixe, pas la grammaire au hasard. Le lot 2019–2021 était déjà connu des tests précédents. Ni le gain directionnel de la grammaire ni une règle générale « préférer l'époque ancienne » ne sont établis. La suite utile est d'évaluer, sur plusieurs plis chronologiques préspécifiés, une sélection d'historique par ressemblance de régime, contre récent et historique long, sans choisir d'année en regardant son score futur.

[Archive de l'émetteur](https://www.spdrgoldshares.com/usa/gld/) : nouveau SHA du fichier, mais **six scores reproduits à l'identique** et mêmes effectifs que le premier pilote. Aucune valeur 2022–26 lue. Mutation des cibles MONITOR sans effet sur les huit jeux de prévisions (quatre fenêtres, deux modèles). Pas de cours publié ni export par cas.

Rejeu `python check.py <archive XLSX> <check.py du premier pilote>`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json).