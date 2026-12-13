# GRAM : le rang d'un franchissement est parfois reconstructible

[Protocole avant essai](PROTOCOL.md) · [Code](check.mjs), `node check.mjs`.

Pour un paquet mono-signe de **n** exécutions strictement positives dont la somme est **Q** unités entières, et un seuil résiduel **k** inclusif situé dans le paquet, le premier rang possible va de **max(1,k−Q+n)** à **min(n,k)**. À un rang **i<n** compatible, le dépassement peut aller de zéro à **Q−(n−i)−k** ; au dernier rang il est fixé à **Q−k**. Argument : le préfixe avant le passage contient au moins i−1 unités, le suffixe au moins n−i. Pour la réciproque, donner une unité à chacune des i−1 premières exécutions, atteindre la valeur voulue à i, puis distribuer le solde en entiers positifs.

Le contrôle exhaustif sur **16 383 compositions**, **1 015 triplets (Q,n,k)** et **212 993 passages** confirme toutes les possibilités (6 748 paires rang/excès sommées). Dans cet univers uniformément énuméré, le rang est fixé sur **365/1 015** triplets, pas toujours perdu ni toujours connu. Par exemple pour Q=9,n=3,k=4, les tailles 4+1+4 et 1+1+7 ont des rangs et dépassements différents.

Pour une source agrégée, ne modéliser un token de rang exact que si les bornes se rejoignent et l’unité minimale est qualifiée ; sinon conserver l'intervalle. Ce n'est pas une fréquence attendue du marché. Aucun fit ni prédiction BTC.