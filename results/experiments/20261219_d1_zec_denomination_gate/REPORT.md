# ZEC : changer la devise change 27 des 91 directions

[Protocole](PROTOCOL.md) · [Code](check.py). Neuf ZIP Binance spot quotidiens d’octobre à décembre 2019, neuf empreintes SHA-256 concordantes avec les fichiers CHECKSUM officiels. Les trois marchés ont chacun 92 dates civiles complètes, sans trou, doublon ni horloge incohérente. Les 91 comparaisons entre clôtures consécutives utilisent exactement les mêmes dates ; deux sorties identiques.

| Mois de la clôture finale | Comparaisons | ZEC/BTC ≠ ZEC/USDT | ZEC/BTC ≠ quotient ZEC/USDT ÷ BTC/USDT |
| --- | ---: | ---: | ---: |
| Octobre | 30 | 8 | 1 |
| Novembre | 30 | 13 | 0 |
| Décembre | 31 | 6 | 0 |
| **Total** | **91** | **27 (29,67 %)** | **1 (1,10 %)** |

Classes baisse/égalité/hausse : ZEC/BTC 51/0/40, ZEC/USDT 51/1/39, quotient 52/0/39. Le quotient donne le même signe que la paire cotée dans 90/91 cas sur ce lot, mais un cas suffit à exclure son emploi comme copie exacte d’étiquette. Les directions des deux devises ne sont pas des preuves indépendantes du transfert d’une grammaire.

Reproduction : trois symboles, trois mois, intervalles 1d depuis `https://data.binance.vision/data/spot/monthly/klines/{symbole}/1d/{symbole}-1d-2019-{mois}.zip`, avec suffixe `.CHECKSUM` pour chaque empreinte. Exécuter `python check.py <dossier>`. Les closes sont vérifiées aux mêmes fins civiles de bougie, pas à l’heure de réception attestée. Aucun assemblage de série, calcul prédictif ou accès à la réserve.
