# H+1 · Les quatre fenêtres historiques fUSD ne sont pas accessibles

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). L’[API publique des exécutions Bitfinex](https://docs.bitfinex.com/reference/rest-public-trades) décrit taux et durée pour les symboles de financement. La [documentation du produit](https://support.bitfinex.com/hc/en-us/articles/115003428165-Margin-Funding-on-Bitfinex) distingue le financement de marge de la cotation au comptant ou d’un contrat perpétuel. Cette piste utiliserait le coût d'un financement cash USD, pas le funding du perpétuel BTC.

Sur les quatre lectures strictement bornées, les deux fenêtres 2019/2020 ont renvoyé une erreur URL sans données, et les deux fenêtres de 2021 un **HTTP 403**. On n'en déduit pas zéro activité ni la cause du refus. Aucun autre hôte, accès privé ou contournement essayé. Le schéma de flux et sa couverture n’ont pas été validés sur un seul cas ; pas de calcul de taux ou de signe, pas de fit, pas de score.

Rejeu borné : `python check.py DOSSIER_LOCAL`. Une source de financement indépendante explicitement accessible et documentée sera préférable à des relances identiques. Réserve fermée, aucun ordre, aucun achat.
