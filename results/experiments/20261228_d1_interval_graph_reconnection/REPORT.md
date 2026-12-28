# Reconnexion des intervalles OHLC · J+1

[Protocole avant résultats](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 48 évaluations sur six fenêtres historiques, 7 776 mots synthétiques, 38 880 préfixes ; parcours de graphe et balayage concordent, invariances et retard exact vérifiés. Les 3 témoins diffèrent en synthétique sur 144 / 6002 / 7128 mots. Deux replays identiques et deux replays identiques après ajout du diagnostic sans fit.

| Année DEV | LAST | RECONNECT | MERGE | OVERLAP | FIX4 | CLOCK-LAG | TOKEN-LAG | Borne RECONNECT−LAST (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 53,217 | 53,217 | 50,012 | 50,012 | 54,064 | 52,053 | 3,320 |
| 2016 | 53,068 | 50,833 | 50,833 | 49,460 | 49,460 | 49,496 | 51,154 | -8,121 |
| 2017 | 46,597 | 49,737 | 49,737 | 48,537 | 48,537 | 53,836 | 51,270 | -2,118 |
| 2018 | 44,368 | 53,038 | 53,038 | 53,080 | 53,080 | 51,156 | 47,220 | 3,140 |
| 2019 | 51,005 | 54,598 | 54,598 | 48,945 | 48,945 | 51,122 | 55,313 | -3,263 |
| 2020–21 | 57,362 | 53,243 | 53,243 | 50,660 | 50,660 | 49,860 | 51,971 | -9,099 |

**Conclusion : le mécanisme de clôture est entièrement dégénéré sur ce corpus.** Le diagnostic postérieur sans réentraînement confirme 456 frontières RECONNECT et MERGE toutes à exactement 8 bougies, aucune fermeture anticipée ; 913 OVERLAP toutes à 4, comme FIX4. Les deux premiers bras sont donc des horloges fixes huit, le troisième est FIX4. AGE reproduit LAST. Le signal de structure n'est pas isolé des durées fixes, même si les fixtures prouvent une distinction théorique. Les écarts à LAST, dont 2015 et 2018 positifs, ne mesurent pas la reconnexion. Sur 731 jours 2020/21, RECONNECT 53,243 % vs LAST 57,362 %, 176 réparations et 200 dégradations, borne −9,099 pp. Aucun avantage confirmé, pas de retune des seuils ni passage H1 motivé par un gain. Un éventuel pilote H1 devrait d'abord mesurer si la règle produit réellement des clôtures anticipées, sans fit si dégénérée. Réserve fermée. Les prix et prévisions par cas ne sont pas publiés. 

Reproduction : `node run.js <CSV Bitstamp borné à l'extrait épinglé par le protocole>`. 
