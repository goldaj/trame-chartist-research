# GRAM — laisser un repos en place peut changer la découpe

`101221` et `112021` ont les mêmes impulsions (11221), la même durée et les mêmes intervalles entre événements au sens du multiensemble (1,1,1,2). Seul le deuxième ferme, à la minute 6 : le dernier intervalle entre deux impulsions de la voix 1 passe du rang court au rang long par rapport à la voix 2. La position du silence (0) est donc une information différente du nombre de silences ou de l'ordre des impulsions.

**88 452** mots synthétiques, **18 500** fermetures, et **12 118** cas changent lorsqu’on compte en événements plutôt qu’en minutes. Les deux tests sont identiques, les voix interchangeables, et les préfixes ne changent pas en ajoutant une suite. [Protocole avant test](https://github.com/goldaj/trame-chartist-research/commit/f893203cbc869e4547d37765fc0f646dd0f969c2). Aucun marché ; le bon témoin utilise les mêmes impulsions et les mêmes origines, mais ignore le temps de repos.
