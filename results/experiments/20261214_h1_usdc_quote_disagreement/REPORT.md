# H+1 — la conversion USDC change rarement le sens du BTC

Sur **8 725 heures Bitstamp/Binance appariées en 2021**, la conversion BTC/USDC synthétique inverse le sens de BTC/USDT direct **54 fois (0,62 %)**. La variante alimentée par le cours de change de l’heure précédente déclenche 52 fois ; seulement **13 changements se recoupent**. L’horloge de la cotation modifie donc le petit masque sans établir l’utilité prédictive d’un des deux.

| Règle | Précision équilibrée locale | Globale avec repli CUT | Réparations / dégâts |
|---|---:|---:|---:|
| CUT | 53,760 % | 55,714 % | — |
| Conversion USDC contemporaine | 53,715 % | 55,706 % | 8 / 12 |
| BTC/USDT direct, même masque | 53,691 % | 55,701 % | 14 / 20 |
| BTC/USD Bitstamp, même masque | 53,772 % | 55,717 % | 10 / 9 |
| Conversion USDC retardée, propre masque | 53,783 % | 55,719 % | 11 / 9 |

**Pas de gain confirmé :** tous les intervalles appariés par jours incluent zéro. Même la correction parfaite des **22 erreurs CUT** du masque contemporain ne porte le score global qu’à **55,765 %**. Le contrôle retardé donne **32 erreurs** et un plafond de 55,788 %, pas une meilleure stratégie démontrée. La conversion utilise un quotient de deux cours Binance ; elle ne prétend pas mesurer directement BTC/USDC, assimiler USDC à USD, ni démontrer un décalage d’arrivée inter-plateformes.

Clôtures Binance avec contrôles d’unicité, de cadence et de taille de bougie, SHA-256 comparé aux fichiers officiels d’accompagnement ; Bitstamp M1 et référence épinglés dans le [code](usdc_quote_disagreement.py). Une heure entière est laissée entre la fermeture de l’entrée et l’origine. Aucun ajustement ou accès 2022–26.

Rejeu : `python usdc_quote_disagreement.py exotic54/private_predictions.npz input/BTCUSD_bitstamp_1min_2021.csv.gz crossvenue02 pegstress_sources`.
