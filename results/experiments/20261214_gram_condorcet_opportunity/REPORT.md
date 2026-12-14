# GRAM · Chercher trois triplets plutôt qu’un crée des cycles même sans signal

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 13 824 combinaisons synthétiques de trois classements stricts de quatre paquets. Le premier triplet ferme immédiatement 768 fois. Parmi les **13 056** cas encore ouverts :

- Continuer avec le triplet contigu ou choisir un seul triplet enjambé fixé donne exactement **648 fermetures (4,96 %)** pour chacune des trois possibilités. Les mots ne sont pas les mêmes : `[[0,1,2,3],[1,2,3,0],[2,0,3,1]]` cite un enjambé exclusif par rapport au contigu.
- Autoriser les trois triplets au même instant produit **1 584 fermetures (12,13 %)**, environ **2,44 fois** plus. Sur 360 fronts, deux cycles sont disponibles ; 120 fronts présentent des orientations opposées (**7,58 %** des 1 584).
- Les 1 680 cas où deux classements sont identiques n'émettent jamais, car ces deux classements forcent alors leur ordre transitif. Les résultats uniformes ne quantifient pas la fréquence de cette situation en marché.

Le prochain contrôle BTC doit fournir aux bras le même nombre de triplets par instant et fixer le traitement des orientations opposées avant les labels (abstention de ce sous-token, ou règle prespécifiée). Plus d’émissions, à elles seules, ne donnent ni meilleur découpage ni gain de direction. Rejeu `python check.py`.
