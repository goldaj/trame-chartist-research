# Rappel conditionnel non contigu — transfert ZEC/BTC J+1

**Verdict : pas de transfert marché.** 1461 journées natives BTC/USD Bitstamp et ZEC/BTC Binance 2018–21, 48 ZIP/CHECKSUM ZEC et 4 fichiers BTC identiques à la qualification antérieure. 712 TRAIN dont 214 validation interne, 731 MONITOR. Même grille et mêmes candidats que le contrôle injecté #49 ; nouvelle cible relative et historique BTC de taille égale. 

| Cible | Bras | Couple | BA | Delta LAST (pp) | Borne inf. (pp) | Changements | Réparations / dégradations |
|---|---|---|---:|---:|---:|---:|---:|
| BTCUSD | LAST | 1,1 | 57.362 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | FIXED | 1,1 | 57.362 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | ADAPT | 1,1 | 57.362 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | TWO-TAP | 2,16 | 50.725 % | -6.637 | -11.466 | 366 | 160 / 206 |
| BTCUSD | SWAP | 1,1 | 57.362 % | 0.000 | 0.000 | 0 | 0 / 0 |
| ZECBTC | LAST | 1,1 | 52.700 % | 0.000 | 0.000 | 0 | 0 / 0 |
| ZECBTC | FIXED | 16,16 | 50.435 % | -2.265 | -6.460 | 366 | 178 / 188 |
| ZECBTC | ADAPT | 8,16 | 46.522 % | -6.178 | -10.338 | 370 | 166 / 204 |
| ZECBTC | TWO-TAP | 8,16 | 48.146 % | -4.554 | -8.653 | 351 | 154 / 197 |
| ZECBTC | SWAP | 16,8 | 51.875 % | -0.825 | -3.955 | 218 | 116 / 102 |

BTC ADAPT, FIXED, SWAP choisissent (1,1) et reproduisent exactement LAST 57,362 %, à taille TRAIN réduite. Le candidat conditionnel n'est donc pas une nouvelle grammaire effective de décision sur ce lot. ZEC/BTC ADAPT (8,16) fait 46,522 % contre LAST 52,700 %, 166 réparations/204 dégradations, borne −10,338 pp. SWAP (16,8) 51,875 %, mieux que ADAPT mais pas devant LAST. Les 370 modifications ADAPT ne manquent pas de diversité ; leur direction n'est pas utile. Le mécanisme détectable sur signal injecté ne se confirme sur aucune cible de marché ici. Ne pas retoucher les lags sur ces dates. 
Protocole avant fit `d4f847dcac4510265e0c5392c412087449889190`. Deux sorties identiques (0,48 s cumulées Python/NumPy), contrôle hashes, grille, split et causalité PASS. 10 ajustements, deux cibles liées, support historique exploratoire. Reproduction : python runner.py BTC_2018_19 BTC_2020_21 ZECBTC_ARCHIVES. TWIN 56,317 % non apparié. Aucun 60 % confirmé, aucune réserve ni promotion, pas de prix brut ou conclusion financière.
