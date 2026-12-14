# H+1 · Un jeton de rang observable, distinct d’un chemin de marché reconstruit

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| Année | Origines complètes | Croisements stricts, tokens | Intervalles canoniques, tokens | Polarité canonique non nulle | Inversions strictes vs inventaire trié |
|---|---:|---:|---:|---:|---:|
| 2017 | 8753 | 8 | 5506 | 978 | 432 |
| 2018 | 8760 | 7 | 5569 | 950 | 428 |
| 2019 | 8760 | 6 | 5644 | 919 | 386 |
| 2020 | 8760 | 6 | 5798 | 989 | 394 |
| 2021 | 8759 | 16 | 5611 | 1007 | 431 |

Les 43 émissions strictes sont toutes reproduites par le bras canonique. Le nouveau support tient à la définition différente, pas à une récupération des échanges invisibles. Sous la règle d’un signe commun provenant du dernier bloc déjà disponible, toutes les décompositions adjacentes minimales ont le même produit dans chacun des 72 cas ordonnés/signes de trois places. Plus de quatre tokens canoniques sur cinq gardent une polarité nulle, même si leur matrice n’est pas nécessairement l’identité. Ne pas traiter une différence avec zéro comme une inversion.

Le contrôle d’origine du dépôt rejette les heures futures et les trous. Les rangs sont calculés sur les douze blocs de trente minutes entièrement terminés avec une heure de garde ; le calcul ne lit aucun label ni probabilité. Un futur essai doit comparer la polarité au tri, au simple signe du bloc précédent et à un témoin activation/fréquence à front identique. Aucune conclusion BTC, aucun prix unitaire ni réserve.
