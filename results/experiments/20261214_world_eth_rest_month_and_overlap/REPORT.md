# WORLD : juin 2019 presque complet, mais une bougie est raccourcie

L'[API publique Binance spot](https://developers.binance.com/en/docs/products/spot/rest-api) a livré **720 lignes aux ouvertures UTC attendues** pour ETH/USDT en juin 2019. **719** seulement passent le contrôle de durée : celle ouverte le 7 juin à 21 h UTC annonce une clôture **793 540 ms** après l'ouverture au lieu de **3 599 999 ms**. Elle doit rester exclue des fenêtres de 24 h, même si compter les ouvertures donne 100 % de couverture. Les **24 lignes du 5 juin** sont identiques à la récupération précédente sur tous les champs numériques utiles.

La fenêtre du 13 décembre attendue pour confronter REST au ZIP a expiré : concordance inter-route non établie, malgré stabilité intra-API. Ni taux ni prix republiés, aucun backtest. L'outil rejette et consigne une durée raccourcie sans imputation. Le prochain contrôle doit qualifier une fenêtre chevauchante avant de mélanger les deux sources.
