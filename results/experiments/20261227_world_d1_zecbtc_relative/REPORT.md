# ZEC/BTC : source relative nouvelle et cible distincte J+1

**Nouvelle donnée qualifiée, pas de gain de prédiction.** 48 ZIP mensuels Binance spot ZECBTC et 48 CHECKSUM vérifiés (Jan 2018–Dec 2021), 1461 bougies D1 UTC complètes, timestamps ms et fin de bougie contrôlés, OHLC/volume valides. 4 archives natives Bitstamp BTC/USD déjà qualifiées, SHA-256 vérifiés, grille commune exacte. Nouveau corpus ZEC provenant directement de [Binance public data](https://data.binance.vision/?prefix=data/spot/monthly/klines/ZECBTC/1d/), instrument référencé par le [catalogue](https://github.com/goldaj/market-data-library/blob/main/catalog/hyperliquid_external_sources_20261102.json) mais nouveau téléchargement couvrant jusqu'à 2021, pas de prétention à remplacer les archives initiales ni à être un prix perpétuel. Aucune archive après 2021. Contrôle de provenance des fichiers, pas de preuve de première réception. 

TRAIN 689, MONITOR 731, 2 cibles × 6 bras. Comparer à témoin frugal sur chaque cible, distinctes dans leur numéraire.

| Cible | Bras | BA | Delta LAST (pp) | Borne inf. (pp) | Changements | Réparations / dégradations |
|---|---|---:|---:|---:|---:|---:|
| BTCUSD | LAST | 57.362 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | OWN | 57.362 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | OTHER | 57.362 % | 0.000 | 0.000 | 0 | 0 / 0 |
| BTCUSD | DETAIL | 50.875 % | -6.487 | -10.099 | 255 | 105 / 150 |
| BTCUSD | LAG | 55.619 % | -1.743 | -5.459 | 203 | 93 / 110 |
| BTCUSD | OTHER-ONLY | 46.907 % | -10.455 | -13.801 | 336 | 130 / 206 |
| ZECBTC | LAST | 52.700 % | 0.000 | 0.000 | 0 | 0 / 0 |
| ZECBTC | OWN | 48.556 % | -4.144 | -8.402 | 375 | 175 / 200 |
| ZECBTC | OTHER | 50.312 % | -2.388 | -7.036 | 397 | 192 / 205 |
| ZECBTC | DETAIL | 50.160 % | -2.539 | -6.633 | 375 | 181 / 194 |
| ZECBTC | LAG | 49.333 % | -3.367 | -7.944 | 461 | 221 / 240 |
| ZECBTC | OTHER-ONLY | 51.188 % | -1.512 | -5.300 | 379 | 187 / 192 |

**Conclusion.** BTC : LAST/OWN/OTHER 57,362 %, aucune décision différente ; DETAIL 50,875 % dégrade nettement, LAG 55,619 %, OTHER-ONLY 46,907 %. ZEC/BTC : LAST 52,700 %, OTHER-ONLY 51,188 %, OWN 48,556 %, DETAIL 50,160 %, pas de gain. La faiblesse du témoin OWN sur ZEC/BTC n'autorise pas de retenir une variante qui le dépasse mais reste sous LAST. Les 255 modifications DETAIL BTC produisent 105 réparations pour 150 dégradations ; aucun manque de changement ne peut expliquer cette perte. Aucune règle promue. Ne pas retuner les catégories sur MONITOR. Cette source distincte élargit la base de travail et donne un premier témoin sur ZEC/BTC ; elle ne permet pas de déduire une performance sur les contrats ou une conclusion financière.

Protocole avant fit : `44354e044003f76d63bd4bb5fe784eb8edd9c963`. Deux sorties identiques (0,77 s cumulées Python/NumPy), puis verrouillage des 48 SHA observés dans runner.py et troisième rejeu identique sans changer les règles. Fixtures causalité et retard PASS. Reproduction : `python runner.py BTC_2018_19 BTC_2020_21 ZECBTC_ARCHIVES` ; ZIP/ CHECKSUM noms et empreintes dans metrics.json et script. Les données brutes ne sont pas publiées, conserver conditions upstream. TWIN 56,317 % historique non apparié. Réserve 2022–26 fermée, aucun 60 % confirmé.
