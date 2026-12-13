# H+1 — la dernière minute est plus sensible que l'heure entière

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Qualification des trois journées](../20261213_h1_trades_guard_replicate/REPORT.md)

Binance spot BTC/USDT, 1, 8 et 22 novembre 2021, **72 heures identiques dans tous les bras**. Flux preneur net calculé sur l’heure entière ou uniquement sur sa dernière minute. On retire les transactions à partir de la borne de coupure, ex æquo inclus.

| Queue retirée | Dernière minute : signe changé / certifié | Heure entière : signe changé / certifié |
|---|---:|---:|
| 1 s | 4 / 67 | 0 / 72 |
| 5 s | 10 / 50 | 0 / 70 |
| 15 s | 10 / 28 | 0 / 69 |

Sur 72 pour chaque nombre ; aucun flux nul. À 5 s, le volume effectivement retiré représente **7,53 %** du volume de dernière minute contre **0,11 %** du volume horaire. « Certifié » signifie que le flux conservé en valeur absolue dépasse le volume brut retiré : même si tout le volume manquant allait dans le sens opposé, il ne renverserait pas le signe. C'est un certificat **a posteriori**, car le volume retiré est mesuré dans l'archive et serait inconnu au moment réel du calcul. Pas de preuve de délai de réception ; retirer cinq secondes ne simule pas exactement une latence connue. Cela justifie de qualifier l'horloge avant de traiter la dernière minute comme un vote indépendant. Aucun score, aucune cible BTC, aucune réserve.

Deux replays exacts avec [schéma Binance Vision](https://github.com/binance/binance-public-data#trades) et empreintes des trois ZIP ; seuls les agrégats sont publiés. Recherche exploratoire non commerciale ; agrégats sous [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) selon les [conditions Vision](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md).