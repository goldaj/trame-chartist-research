# J+1 · À minuit, la conversion BTC/USDC ne change que trois signes

Sur **727 clôtures UTC appariées** parmi 731 cibles entre 2020 et 2021, la conversion au même instant **change 3 signes sur 727 (0,41 %)**. Le témoin, où seul le taux USDC/USDT est décalé d'un jour, en change **9 (1,24 %)**, dont un en commun. Contre le signe BTC/USD Bitstamp, le calcul simultané efface 2 désaccords et en crée 1 ; le retard efface 1 désaccord et en crée 8. À J+1 il y a donc un faible effet dans la direction attendue sur l'accord au comptant, pas de signal prédictif établi.

Deux des trois changements couvrent une erreur TWIN (une de chaque classe). Corriger uniquement et parfaitement ces deux erreurs plafonnerait à **56,593 % contre 56,317 %** sur les **731** dates, sans rapport avec le seuil 60 %. Le témoin couvre cinq erreurs et son plafond descriptif atteint 56,970 %. Ce sont des budgets avec connaissance de la cible, pas des modèles. Comparer à la référence locale 56,317 %, pas aux 54,521 % globaux.

Précontrôle UTC : trois fixtures, incluant les transitions DST et une lacune, conformes. 48 archives ZIP vérifiées ; 7/6 clôtures horaires Binance non canoniques rejetées avant sélection de minuit. Bitstamp exige les 60 minutes de la dernière heure, pas une preuve de complétude journalière ; le prix de fin est seul utilisé. USDC n'est pas USD ; pas de parité observée ni causalité entre places. Aucun ajustement, réserve et production intactes.

Rejeu depuis la racine des données avec `python replay.py input/BTCUSD_bitstamp_1min_2020.csv.gz input/BTCUSD_bitstamp_1min_2021.csv.gz crossvenue02 pegstress_sources daily39/private_predictions.npz`. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques](metrics.json).
