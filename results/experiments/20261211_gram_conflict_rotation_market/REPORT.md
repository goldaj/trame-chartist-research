# Rotation COIN-M/USD-M : même nombre de mots, aucune frontière commune après décalage

Rejeu mécanique de la [coupe à rotation](../20261211_gram_conflict_rotation_cut/REPORT.md) sur les deux archives [du 1er novembre 2021](../20261211_h1_binance_inverse_oi/REPORT.md). Seuls signes de variation des quantités, pas le notionnel. Sur **286 fenêtres appariées**, 24 frontières de rotation et 39 frontières du témoin de durée. Retarder de cinq minutes le flux USD-M donne aussi **24 frontières**, mais **aucune aux mêmes minutes**. Les frontières sont stables par préfixe et par échange des marchés dans le bras non retardé.

Ce résultat établit une sensibilité à l’alignement dans les archives, **pas** que les deux flux ont été historiquement publiés en même temps ni que la coupe prédit quelque chose. Pour un pilote futur, garder l'âge de chaque flux, imposer une garde commune et comparer à un témoin de densité ; ne pas corriger le décalage a posteriori avec les labels. Une seule journée, aucune nouvelle grammaire validée au compteur.

Rejouer `python run.py <ZIP COIN-M 2021-11-01> <ZIP USD-M 2021-11-01>`. Attribution Binance Vision ; statistiques dérivées sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Recherche non commerciale, aucune donnée par cas, compte ou réserve.
