# Premier passage : les deux ordres extrêmes ne couvrent pas tous les cas

La propagation exacte et toutes les permutations concordent sur 1 383 paquets synthétiques. Le solde final sort de l’intervalle dans 1 102 cas, dont 558 où l’ordre des transactions autorise les deux premiers côtés. Sur 281 paquets dont le solde reste intérieur, 184 contiennent un franchissement dans tous les ordres ; la mesure atomique ne l’observe pas. Ces fréquences ne sont pas des taux de marché.

Exemple : solde initial −1, paquet `[-2,+1,+2]`, barrières ±2. Les tris ascendant et descendant donnent l’un et l’autre côté ; l’ordre `+1,+2,-2` franchit effectivement le seuil, mais `+1,-2,+2` aussi. L’ordre `+2,-2,+1`, en revanche, reste intérieur (1,−1,0) : « pas de franchissement » doit également rester possible. Les deux tris manquent au moins un résultat dans 70 cas.

Pour le pilote Bitfinex, distinguer la règle **atomique** sur sommes par timestamp et la règle **premier passage transactionnel**, dont le côté n’est pas publié si l’ordre observé ne permet pas de le certifier. Ne pas réintroduire l’ordre des identifiants sans preuve de sa sémantique. Aucun résultat de performance.

[Protocole](PROTOCOL.md) · [Code](gram_first_passage_tied_batch.py) · [Mesures](metrics.json).