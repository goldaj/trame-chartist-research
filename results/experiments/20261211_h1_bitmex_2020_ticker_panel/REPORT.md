# Quatre nouvelles journées BitMEX en 2020

Premiers jours UTC de mars, juin, septembre et décembre 2020 : respectivement 93 559, 101 899, 80 266 et 143 651 lignes de ticker XBTUSD. **419 375 réceptions** en quatre journées disjointes, avec champs de taux, taux prévu, échéance, intérêt ouvert, prix de marquage et prix de référence non vides. En ajoutant les [captures déjà qualifiées en 2019 et 2021](../20261211_world_bitmex_funding_receipt/REPORT.md), la source couvre six jours sondés. Les messages ne font pas 419 375 exemples de H+1. Le prix de marquage n'est pas le prix d'une transaction ; il doit rester séparé de la prime brute Kraken.

[Source du producteur](https://docs.tardis.dev/historical-data-details/bitmex), rejeu `python collect.py cache` avec vérification du jour et de l'instrument ; décodage borné à 32 Mo par jour, collecte séquentielle. Empreintes, dans l'ordre :
- `eeff3f4cd4c64a4913366eb4475902f92c0511e7f050cf922b907966a987ca37`
- `ed5a6b635bdd002be302e5df6c521c0fee8ba3c9b865aedb5124f61727d3169a`
- `f712831fb8f89cdfedc82d58086b38d1173c2ebae424288faf7a009be837fc3d`
- `99d0d22c9ac5299dabd00b55784eab77d436c4c5c4ea5d083976692bd00fc23a`

Le test suivant peut être un pilote figé sans ajustement, à fenêtre commune, qui distingue mouvement de la prime et changement d'intérêt ouvert, avec témoin retardé. Les dates test ne sont pas un historique continu, aucune réserve n'a été lue. Pas encore de score.
