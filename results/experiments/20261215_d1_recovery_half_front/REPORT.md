# J+1 · Le premier retour à mi-chemin ne bat pas TWIN

Une fois le premier écart de 0,5 % en log dépassé, le niveau de récupération reste gelé, indépendamment des extrêmes futurs. Le test différencie donc un retour confirmé, puis éventuellement reperdu, de l'état constaté seulement à la fin de la fenêtre. La fixture vérifie cette différence; elle ne suffit pas à prévoir le jour suivant.

| Bras | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Quarts sans front | 57,85 % | 52,46 % |
| Premier retour | 55,93 % | 51,64 % |
| Premier retour en chemin miroir | 56,67 % | 54,13 % |
| Retour évalué en fin de fenêtre | 56,49 % | 51,11 % |

Premier retour : 16 corrections/20 dommages en 2020, 17/32 en 2021 (2021 IC95 % par mois −8,56 à −0,56 pp). Le miroir est meilleur que la chronologie pour la BA les deux années et pour le Brier; même lui ne dépasse pas TWIN en BA. L’état de fermeture est un vrai changement de représentation, sans avantage prédictif mesuré. Aucun nouveau seuil essayé.

[Protocole](PROTOCOL.md) gelé au commit `136e8be883db2732df17e17d8cc04a6e87e672c9`. 356 cas TRAIN 2019; validation 366/364, 358/357 avec données; TWIN sans historique complet. Test UTC réussi. Rejouer en CPU monothread : `python check.py <archives-BTCUSDT> <TWIN-gelé> ../20261215_h1_trade_size_regime/check.py ../20261215_d1_trade_size_vote/check.py`. [Résultats agrégés](metrics.json), [code](check.py). Réserve fermée.