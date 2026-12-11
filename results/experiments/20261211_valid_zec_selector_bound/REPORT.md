# VALID · Même un sélecteur parfait entre les deux votes ZEC reste sous 60 %

Audit des **prédictions déjà gelées** des comparatifs [BTC H+1](../20261211_h1_btc_zec_conflict/REPORT.md) et [BTC J+1](../20261211_d1_btc_zec_conflict/REPORT.md). L'oracle garde la référence et ne choisit un bras que lorsqu'il corrige effectivement une erreur. La somme des réparations des bras est un plafond (des réparations peuvent se recouvrir). En allouant même toutes les réparations à la classe la plus rare, chacune apporte au maximum (1/(2n_{min})) à la précision équilibrée.

| Horizon | Référence | Nouvelles corrections parfaites minimales pour 60 % | Réparations maximales, ZEC frais + retardé | Plafond |
|---|---:|---:|---:|---:|
| H+1 | 55,714 % CUT | 1 825 | 1 442 | **59,101 %** |
| J+1 | 54,521 % TWIN | 93 | 26 | **56,063 %** |

Même en ajoutant le bras BTC 6 j au sélecteur J+1, on obtient au plus **57,486 %** ; à H+1 l'ajout du troisième bras donne une borne lâche **61,727 %**, donc ne prouve rien dans un sens ou dans l'autre sans mesurer le recouvrement réel. Une nouvelle règle qui agit sur d'autres erreurs n'est pas couverte par ces bornes. Ne pas entraîner un routeur entre les seuls deux bras ZEC pour chercher 60 %.

Sources des effectifs rares : [capacité horaire BTC–ETH](../20261211_valid_cross_return_sign_budget/metrics.json) (21 289 origines déduites de la borne non arrondie), [budget quotidien](../20261211_s3r_d1_third_source_budget/metrics.json) (843 jours). [Code](budget.cjs) · [Calcul](metrics.json). Aucun fit ni prédiction future.
