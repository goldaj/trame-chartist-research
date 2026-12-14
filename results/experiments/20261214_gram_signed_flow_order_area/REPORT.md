# GRAM · Mesurer l’ordre des flux même quand des transactions ont le même timestamp

Le signe de l’aire indique si, **pondérés par leur taille**, les achats précèdent plutôt les ventes ou l’inverse. À mêmes totaux (2 unités de chaque côté), « achats puis ventes » donne +4, « ventes puis achats » −4. Ce n’est ni le déséquilibre final ni une mesure de prix.

À timestamp égal, la partie de l’aire entre groupes est fixe. Pour un groupe de volumes B et S, toutes les contributions mixtes vont dans le même sens lorsqu’on met tous les achats avant les ventes (et l’inverse). Cela atteint exactement ±BS ; les bornes se somment, sans affirmer que tous les points intermédiaires sont atteignables. L’intervalle certifie un côté strict seulement s’il exclut zéro. Division possible par B_total × S_total si les deux côtés existent ; le résultat est dans [−1,+1].

Sur 4 096 mots et **147 456** ordres compatibles (groupes 3+3), les bornes retrouvent tous les extrema. Le signe non nul de l’ordre de fichier n’est pas garanti dans **1 920** mots ; dans **1 950**, les deux signes stricts sont atteignables. Avec 2+2+2, 1 066 signes de lecture non garantis, pour 32 768 ordres : la taille des coïncidences compte. Exemple : deux groupes [1,−2,−2] donnent +8 dans l’ordre du fichier, mais l’intervalle exact est [−8,+8].

Le certificat porte sur des permutations à timestamps égaux, pas sur un horodatage de réception indépendant. Il prépare un contrôle de champ, pas un backtest. `node run.js` · [Protocole](PROTOCOL.md) · [Métriques et fixtures](metrics.json).