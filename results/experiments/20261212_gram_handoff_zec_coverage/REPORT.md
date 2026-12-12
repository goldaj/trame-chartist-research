# GRAM · Le retournement de désaccord clôture 224 fois sur BTC–ZEC

[Protocole](PROTOCOL.md) · [Code](check.py) · [Archives épinglées](../20261212_h1_zec_btc_relative_disagreement/sources.json). La règle fonctionne sur la grille horaire 2021 avec une heure de garde : **224 émissions** (2,56 % des 8 760 heures), 160 de trois heures et 64 de quatre heures. A ouvre 102 fois, B 122 fois. Le passé n'est pas réécrit lors des contrôles de préfixe.

| Période | Émissions | Contenus distincts sans ordre | Contenus avec les deux premiers ordres | Contenus avec au moins 12 cas de chaque ordre |
|---|---:|---:|---:|---:|
| Année | 224 | 8 | 7 | 2 |
| Premier semestre | 124 | 7 | 6 | 2 |
| Second semestre | 100 | 8 | 6 | 1 |

Contenu = durée, nombres A/B et signe de l'accord de clôture. Un test prédictif devra regrouper les cellules à l'avance ou prévoir un repli ; les rares sous-cellules ne suffisent pas à régler un modèle riche. Aucun label, ni score, ni ouverture de réserve. Le panel est spot Binance et Bitstamp, pas le natif du bot. Les agrégats dérivés de [Binance Public Data](https://github.com/binance/binance-public-data) sont réservés ici à la recherche non commerciale, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md) et [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Rejeu : `PYTHONPATH=. python check.py DOSSIER MANIFESTE` depuis le checkout TRAME avec le chemin du script de cet essai.
