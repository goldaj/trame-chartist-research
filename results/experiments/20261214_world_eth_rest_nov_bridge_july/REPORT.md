# WORLD : juillet 2019 complet, raccord temporel avec juin exact

L'[API publique Binance spot](https://developers.binance.com/en/docs/products/spot/rest-api) a livré **744/744 heures complètes** ETH/USDT de juillet 2019, sans doublon ni durée raccourcie. La dernière clôture de juin précède la première ouverture de juillet d'une milliseconde, conforme à l'intervalle de l'API. Les deux mois REST contiennent donc **1 463/1 464** heures valides distinctes, en rejetant la bougie partielle de juin. Cela ne mesure pas combien de fenêtres J+1 restent admissibles côté BTC.

La fenêtre du 12 novembre n'a pas répondu : aucun raccord REST–ZIP démontré, pas de fusion des deux historiques ni de backtest. Essayer prochainement une requête mensuelle sur un mois ZIP déjà qualifié afin de pouvoir différencier le volume REST et des archives d'époque. Aucune valeur réservée, aucune donnée privée ni prix republié.
