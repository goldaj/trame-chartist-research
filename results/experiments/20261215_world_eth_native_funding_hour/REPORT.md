# WORLD · Le funding n'aide pas à prévoir ETH/USDT à H+1

Cible propre : prochaine clôture horaire de la paire **spot ETH/USDT**, pas le BTC. En 2021, enrichir les rendements par les règlements du perpétuel ETH ne bat pas le modèle prix seul, sur 8 693 heures de support commun sur 8 735 où les deux clôtures de la cible existent (42 écartées lors de l'appariement ou de la disponibilité des variables).

| Bras | S1 : 4 307 h | S2 : 4 386 h |
|---|---:|---:|
| Prix seul | 52,253 % | 50,369 % |
| Âge du dernier funding, sans taux | 52,061 % | 50,047 % |
| Valeur et variation du funding | 52,040 % | 50,246 % |
| Un événement de retard supplémentaire | 51,881 % | 49,705 % |

Le funding change 814 puis 1 011 décisions face au prix seul, avec 405/409 et 504/507 corrections/dommages. Différence appariée au second semestre −0,123 pp, IC hebdomadaire [−1,572 ; +1,286]. Brier S2 de 0,250291 contre 0,250000 prix seul, légèrement meilleur au S1 (0,249566 contre 0,249592), pas un gain reproduit. Le télescopage statistique avec le prix spot ou la structure d'un marché perpétuel n'est pas isolé par cette étude. Aucun ajustement ultérieur.

[Protocole](PROTOCOL.md) gelé au commit `b2eec8ff0280ac0717b0867810d71e436c7f5cdb`. TRAIN 2020, 8 681 cas, modèle et seuil inchangés en 2021. 48 archives et SHA vérifiés (spot et funding); trois lignes OHLC 2020 et quatre en 2021 non canoniques exclues. Temps de calcul avec embargo d'au moins une heure, pas une mesure de date effective de réception. Rejeu CPU : `python check.py <archives-spot-2020> <archives-spot-2021> <éventuel-complément-spot> <archives-funding>`. [Comptes](metrics.json), [code](check.py). Réserve fermée.