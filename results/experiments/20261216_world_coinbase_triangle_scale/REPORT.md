# WORLD — Même couple, la reconstruction varie davantage à l’heure qu’à la journée

Les trois séries Coinbase sont complètes sur les deux semaines (168 heures chacune, une ligne hors fenêtre exclue par réponse). L’ETH/BTC natif et la reconstruction ETH/USD ÷ BTC/USD n’ont pas toujours le même signe de rendement, y compris au sein d’une place. Le tableau compare les mêmes heures exactes pour le calcul synchrone et son témoin (dénominateur BTC décalé d’une heure).

| Fenêtre de rendement | Désaccords réels mars 2020 | Témoin décalé | Désaccords réels août 2021 | Témoin décalé |
|---|---:|---:|---:|---:|
| 1 h | 18/166 (10,8 %) | 70/166 | 2/166 (1,2 %) | 61/166 |
| 3 h | 9/164 | 61/164 | 2/164 | 44/164 |
| 6 h | 5/161 | 54/161 | 0/161 | 41/161 |
| 12 h | 2/155 | 38/155 | 2/155 | 28/155 |
| 24 h | 1/143 | 21/143 | 0/143 | 12/143 |

Résidu de clôture absolu (points de base, médiane / p90 / max) : **6,08 / 18,80 / 87,93** en mars 2020 et **1,54 / 4,02 / 11,64** en août 2021. Comparaison illustrative : la première semaine est choisie pour son stress, les fenêtres se chevauchent, la réception et l’instant du dernier trade ne sont pas attestés. Ni faux prix ni arbitrage testés. Pour un token de signe H+1, conserver la provenance natif/reconstitué et ne pas traiter le changement d’unité comme une équivalence. Pour J+1, les écarts sont plus rares dans ces deux fenêtres, sans preuve qu’ils le soient ailleurs.

Requête ETH-USD de mars réussie au deuxième essai, après un échec réseau transitoire ; cinq autres réponses servies depuis le cache au rejeu. Aucun ajustement, modèle de prévision, ni réserve. [Source officielle Coinbase](https://docs.cdp.coinbase.com/api-reference/exchange-api/rest-api/products/get-product-candles) · [Code](check.py) · [Empreintes et comptes](results.json).
