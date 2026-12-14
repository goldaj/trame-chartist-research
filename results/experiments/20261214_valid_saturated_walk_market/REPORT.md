# VALID — le dernier contact suffit à reconstruire l'état

Sur 8 759 heures UTC BTC/USD Bitstamp 2021, le code reproduit la frontière par l'étendue dans toutes les heures. Fusion dans **8 755 en M1** (temps médian 9 min) et **6 276 en M5** (35 min). Dans les 6 276 heures communes, sens de la première fusion différent 2 662 fois ; état terminal différent 4 377 fois, strictement opposé autour de l'état neutre 1 107 fois.

Le témoin « état à la fusion + solde du suffixe » échoue 6 204 fois en M1 et 1 918 en M5. En revanche, **la dernière barrière visitée + le solde postérieur** reconstruit exactement tous les états terminaux qualifiés. Au dernier contact, l'état est connu ; ensuite aucun nouvel écrêtement n'est possible sans produire un contact ultérieur. Il ne faut donc pas attribuer à un automate un avantage sur un témoin qui contient déjà ce dernier contact et le solde qui suit.

Ce test mesure la sensibilité à l'échelle et élimine deux explications concurrentes, sans vérifier un gain prédictif. Si l'on teste un routage, conserver le comparateur de dernier contact, une entrée effectivement disponible avant la décision, les mêmes origines et un témoin sans contenu d'ordre. Pas de réserves, labels ni modèle.

Reproduction : `python valid_saturated_walk_market.py BTCUSD_bitstamp_1min_2021.csv.gz`. Le lecteur joint vérifie l'empreinte et n'interprète pas les valeurs de la bougie qui ferme en 2022.
