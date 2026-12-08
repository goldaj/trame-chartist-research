# H1-451 · DEALERWEEKS : mêmes 745 clés, pas de date de première édition

Les trois relevés de la [Fed de New York](https://www.newyorkfed.org/markets/counterparties/primary-dealers-statistics) demandés par la [route officielle](https://markets.newyorkfed.org/static/docs/markets-api.html) renvoient exactement les dates d’observation attendues. Les mêmes 745 identifiants sont présents aux trois dates, sans doublon. Une partie des champs n’est pas numérique : 96 sur 745 en octobre 2019 et 2020, 90 en 2021. Une clé publiée dans le schéma n’établit donc pas que sa valeur soit utilisable, et un champ non numérique ne vaut pas zéro.

Le contenu confirme le schéma annoncé : aucune date ni heure de première édition, aucun champ de révision. À ce stade, les trois relevés servent à délimiter le vocabulaire disponible, pas à l’intégrer à des prévisions. Prochain pas utile sur cette source : trouver des communiqués d’époque indépendants, non augmenter le nombre de relevés identiques en structure.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/dealerweeks_h1.py), [agrégats et empreintes](metrics.json). Deux répliques identiques ; mauvaise date et doublon rejetés sur fixtures. `python research/token_grammar/dealerweeks_h1.py exotic451/private`. Aucune valeur brute ni nouveau modèle, réserve fermée.
