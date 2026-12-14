# H+1 · Durée terminale du signe mark–indice : pas de gain sur CUT

Protocole préalable 231df81925afa24f3f793946d9edc5057140571e. [Archives Binance](https://github.com/binance/binance-public-data#checksum), 24 ZIP du test PERPDISTANCE intégralement vérifiés. Prix de référence en USDT, pas un prix d’exécution ; cible spot BTC/USD Bitstamp. Dernière clôture t−1h ; 4 336 heures d’entraînement S1 2021, 4 285 observations appariées S2 et 130 replis, réserve intacte. Zéro ligne hors grille ou de durée invalide dans ces fichiers ; ce n’est pas une preuve d’absence de trous ni de disponibilité avant clôture.

| Bras | Apparié (4 285 h) | Avec repli CUT (4 415 h) |
|---|---:|---:|
| CUT | 55,020 % | 54,962 % |
| Niveau terminal + histogramme | 54,416 % | 54,371 % |
| + durée terminale observée | 54,581 % | 54,532 % |
| + durée terminale permutée | 54,258 % | 54,219 % |

La permutation modifie la durée dans 577 cas à autres caractéristiques fixées. 198 réparations et 216 nouvelles erreurs pour le bras observé. Brier apparié observé 0,247831 vs 0,247763 CUT. Bootstrap 6 mois/4 096 tirages, percentiles 5–95 : observé − CUT [−1,163 ; +0,318] pp, − témoin sans ordre [−0,543 ; +0,817] pp, − mélange [−0,123 ; +0,759] pp. Ni preuve d’un effet d’ordre stable, ni gain sur CUT. Pas d'optimisation après observation.
