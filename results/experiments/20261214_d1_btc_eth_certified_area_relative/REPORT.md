# J+1 — retirer le mouvement commun ne crée pas de frontières utiles

Pilote sur **327 mêmes jours UTC 2021**, six sous-fenêtres de 3 h, coupure t−1h et juillet non imputé. En USDT, l’aire de BTC et ETH certifie **deux** jours ; remplacer ETH/USDT par son rendement relatif à BTC certifie **un** jour et ne recouvre aucun des deux autres. La comparaison de signes sur support certifié commun est donc impossible. Le deuxième axe reste un ratio synthétique sur Binance, pas le vrai prix ETH/BTC ni une mesure indépendante du BTC.

| Bras | Jours d’émission | BA locale | BA globale avec repli |
|---|---:|---:|---:|
| TWIN | — | 57,188 % | 54,521 % |
| BTC/ETH directs, certifiés | 2 | 57,495 % | 54,580 % |
| BTC/ETH relatif, certifié | 1 | 56,881 % | 54,461 % |
| Direct, atomique | 92 | 54,738 % | 54,063 % |
| Relatif, atomique | 150 | 50,765 % | 53,359 % |

Le point positif direct ne représente **qu’une réparation** (aucun dommage, IC95 % local par mois [0 ; +0,949] points). Même toutes les erreurs certifiées corrigées, la version directe plafonne à **54,631 %** globalement. Dans la version relative, le seul jour certifié était déjà bien classé par TWIN. La version atomique relative émet plus, mais dégrade le résultat (27 réparations contre 48 dégâts), ce qui ne justifie pas d’ignorer l’incertitude temporelle. La convention atomique ne prétend pas simuler l’ordre des transactions.

Contrôle UTC sur trois dates et deux fixtures du certificat passés ; lots et empreintes d’origine dans le [code](btc_eth_relative_certified_area.py). Pas de fit ni de réserve. Rejeu : `python btc_eth_relative_certified_area.py daily39/private_predictions.npz crossvenue02 triangle864_sources`.
