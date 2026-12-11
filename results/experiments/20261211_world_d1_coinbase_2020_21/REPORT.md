# WORLD · Coinbase quotidien 2020–21 : première fenêtre seulement

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_d1_coinbase_2020_21.py). La première requête (2019-11-29 → 2020-08-31 UTC) a livré 277 dates distinctes de minuit, dont la ligne de bord 31 août exclue du cache logique [début, fin). SHA-256 du résultat : `9ea8ff00589107d945f61dd2027255a44fb9711d2cb928ee45722664f963fc2a`. Ce tronçon couvre les 243 origines de janvier à août avant cette borne avec les 31 jours causaux exigés.

La fenêtre 2020-08-31 → 2021-05-31 a expiré après deux tentatives bornées, dont une sans répéter la première requête. La troisième n'a pas été atteinte par le script séquentiel. **Pas de transfert ni de remplacement des bougies manquantes** ; le seuil de plus de 500 origines reste en vigueur. Reprendre uniquement les fenêtres manquantes, au besoin via des fenêtres plus courtes documentées. Aucune valeur de la réserve n'a été lue ni publiée, aucun score BTC.
