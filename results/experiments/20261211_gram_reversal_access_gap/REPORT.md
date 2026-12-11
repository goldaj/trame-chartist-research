# GRAM · coût d’accès aux retournements

Les distances exactes et leur récurrence locale concordent sur **5 912 permutations** des tailles 2–7. Sur les **16 384 mots** de l’alphabet à quatre lettres, **9 194** (56,12 %) ferment : 3 840 au pas 4, 2 864 au pas 5, 1 524 au pas 6, 966 au pas 7. Renverser le mot change la date ou l’existence de la clôture sur 10 832 mots à histogramme intact.

`1020000` ferme au pas 4 (4 retournements ancrés, 3 libres), tandis que `0210000` ne ferme pas. Les deux mots ont pourtant mêmes lettres et neuf inversions strictes. La garde impose au moins deux mouvements en libre et un accord de coût positif sur un préfixe précédent. La frontière mesure la restriction d’accès, non une différence d’inventaire ou un seul retournement trivial.

Pour le pilote : classer quatre états d’amplitude et de signe à seuils passés, tester durée, histogramme, nombre d’inversions, coût libre sans contrainte et séquence réordonnée à contenu fixe. Le banc est reproductible avec `node research/trame_parallel/gram_reversal_access_gap.js`. Deux sorties identiques. Aucun fit ou score BTC, réserve fermée.
