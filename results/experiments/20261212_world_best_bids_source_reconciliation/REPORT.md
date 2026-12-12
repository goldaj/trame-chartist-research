# WORLD — Les 16 places du fichier concordent avec la table des auteurs

Sur préfixe local SHA-256 vérifié, **16 identifiants distincts** et **16 effectifs sur 16** égaux à la table 1 de [Hautsch, Scheuch et Voigt](https://arxiv.org/html/1812.00595#S4.T1). Le total est exactement **14 008 241**. Bitstamp a 938 483 instantanés et l’indicateur de la table le place en **BTC/USD** ; Binance a 941 399 et est indiqué en **BTC/USDT**. Coinbase Pro est noté GDAX dans le fichier, CEX.IO est noté cex. Les cinq catégories auparavant non identifiées sont Gate, Gatecoin, Liqui, Lykke et xBTCe. L’alignement exact des effectifs soutient que le champ est bien celui des instantanés réussis décrits par les auteurs.

Les auteurs documentent des requêtes API toutes les minutes, pas la borne du délai entre requête et réponse ni le choix d’arrondi de chaque `ts`. La [lecture Bitstamp](../20261212_valid_bitstamp_quote_clock_prefix/REPORT.md) confirme une grille de minute, pas l’heure de réception. La copie a expiré de nouveau au même début de plage (234 881 024), aucun octet supplémentaire. Ne pas répéter le même intervalle ; pour la suite, tester de plus petits segments vérifiés ou le lien de téléchargement de l’API officielle du même fichier, sans déclarer la copie complète avant MD5 éditeur.

Aucun prix ni score. Reproduction : `python check.py quote-cache`. [Protocole](PROTOCOL.md).
