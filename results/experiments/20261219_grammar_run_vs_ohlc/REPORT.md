# Deux bougies OHLC identiques peuvent cacher des rythmes différents

[Protocole](PROTOCOL.md) · [Code](replay.js). Deux exécutions identiques de `node replay.js` sur les 6 561 chemins synthétiques.

| Information conservée | Groupes ambigus / groupes | Chemins dans les groupes ambigus |
| --- | ---: | ---: |
| OHLC et durée | 65 / 95 | 6 022 |
| OHLC, durée, effectifs des signes | 122 / 171 | 5 968 |
| Même information et longueur maximale | 0 / 387 | 0 |

Les nombres de groupes changent avec la partition ; comparer le nombre de chemins, pas le 65 au 122 pris isolément. Exemple : sept pas négatifs après un pas nul donnent une suite de 7 ; placer le pas nul après le premier pas négatif donne une suite de 6. Même ouverture 0, plus haut 0, plus bas et clôture −7, même durée et mêmes effectifs.

Ce contre-exemple prouve une non-redondance structurelle sur le codage choisi. Les fréquences de l’énumération ne décrivent pas les marchés, et l’information supplémentaire ne dit pas si le prochain mouvement est mieux prédit. Pour un futur témoin de marché, comparer mêmes origines et effectifs de signes, avec et sans la suite, sur données fines clôturées. Aucun score ni accès à la réserve.
