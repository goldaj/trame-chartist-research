# SCE : joindre sur le mois mesuré avance le niveau annuel dans près d’un quart des jours

[Protocole avant analyse](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json). 42 317 heures et 1 764 minuits UTC sur le même support. « Différent » signifie différent de la garde retenue (lendemain minuit New York), **pas** que chaque ligne contamine une prédiction ni que l’heure de publication a été mesurée.

| Grille comparée | Jointure | Édition différente | Niveau 1 an différent | Niveau 3 ans différent | Écart différent |
|---|---|---:|---:|---:|---:|
| Horaire UTC | Mois enquêté jusqu’à fin de mois | 36.61 % | 22.65 % | 26.37 % | 24.95 % |
| Horaire UTC | Jour de publication à 00 UTC | 3.88 % | 2.34 % | 2.67 % | 2.61 % |
| Minuit UTC | Mois enquêté jusqu’à fin de mois | 39.29 % | 24.26 % | 28.23 % | 26.76 % |
| Minuit UTC | Jour de publication à 00 UTC | 6.58 % | 3.97 % | 4.54 % | 4.42 % |

L’étiquette de mois donne la dernière valeur **5 j 5 h à 16 j 5 h** trop tôt par rapport à la garde, selon le communiqué. La proportion d’éditions différentes dépasse celle des niveaux différents : quand la médiane se répète, l’âge de l’édition peut tout de même être faux. Un modèle à deux âges a donc besoin d’une horloge même quand la valeur est stable. La jointure « jour de publication à 00 UTC » est une anticipation de la garde, qui n’est pas à elle seule une preuve d’une fuite relative à la minute de livraison réelle.

Rejeu `node check.js ../20261212_world_sce_release_registry/register.csv`. Pas d’ajustement de modèle, aucun score ou réserve ouverte.
