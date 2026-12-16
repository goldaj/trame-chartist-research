# H+1 · Un ratio d’amplitude rétablit les quatre classes, sans gain stable en token exact

| Token exact (signe CUT et amplitude) | 2020, 8 689 h | 2021, 8 760 h |
|---|---:|---:|
| Compteur direct en trois régimes | 19,69 % | 19,69 % |
| Ratio 24 h, mis à jour après réponse | **20,42 %** | 19,18 % |
| Ratio 24 h, distribution TRAIN figée | 20,39 % | 19,13 % |
| Ratio avec échelle retardée de 168 h | 16,53 % | 17,18 % |

Le ratio utilise la médiane récente comme unité continue, puis projette la distribution sur les quartiles absolus gelés. Il émet le deuxième quartile **1 544 et 1 173 fois**, contre zéro pour le compteur direct. La perte logarithmique d’amplitude baisse sur les deux lots, **1,3184→1,3048** et **1,3392→1,3269**. Mais le score exact gagne **63 tokens** en 2020 (écart apparié par mois +0,37 à +1,06 point) et en perd **45** en 2021 (−1,11 à 0,00 point). L’alphabet complet et une meilleure estimation des probabilités ne garantissent pas plus de bonnes décisions.

Apprendre après chaque clôture ajoute seulement **2 et 4** tokens exacts au ratio figé, sans gain net établi. Direction CUT inchangée (**56,81 % et 53,81 %**). La mutation du futur ne change aucune émission jusqu’à sa première clôture. Les lots sont exploratoires ; réserve intacte. Limites : une seule place et deux années, approximation par classes logarithmiques, pas de contrôle d’une calibration spécifique par quartile. Un prochain test peut mesurer la calibration par classe et vérifier la stabilité inter-places avant de complexifier l’alphabet.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Chiffres](results.json). Commande : `PYTHONPATH=. python check.py frozen_loader.py`, [chargeur épinglé](../20261216_h1_token_amplitude_scale/frozen_loader.py), depuis le dossier des entrées déjà qualifiées.
