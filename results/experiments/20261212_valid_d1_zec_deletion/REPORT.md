# VALID · Le petit écart ZEC tient surtout aux jours sans hausse

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py) · [Backtest source](../20261212_d1_zec_guarded_disagreement/REPORT.md). Sur 177 origines, le candidat corrige **3 erreurs et en ajoute 1** les jours sans hausse ; les jours de hausse, il en corrige **3 et en ajoute 4**. Le gain équilibré +0,633 point ne signifie donc pas qu'il améliore le rappel des hausses.

- Retirer une à une les 11 décisions modifiées donne un écart vs TWIN de **+0,052 à +1,242 point**, sans inversion isolée.
- Retirer un mois entier donne **0 à +1,389 point** ; sans juillet, égalité avec TWIN. Le candidat ne bat le retardé que dans **deux des six retraits**. Aucun mois ni horizon n’a été sélectionné à partir du diagnostic.
- On garde le verdict exploratoire : le léger écart ne suffit pas pour recommander le modèle et peut disparaître avec la période. Le contrôle ne constitue pas un test indépendant.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_d1_zec_deletion/check.py results/experiments/20261212_d1_zec_guarded_disagreement/check.py DOSSIER MANIFESTE`. Données de marché de [Binance Public Data](https://github.com/binance/binance-public-data), statistiques agrégées pour recherche non commerciale, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Spot Binance et non marché natif Hyperliquid ; aucune donnée à l'origine publiée, réserve fermée, pas d'ordre.
