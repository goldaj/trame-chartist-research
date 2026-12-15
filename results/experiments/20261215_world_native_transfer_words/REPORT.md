# Changer de corpus : apprendre sur d’autres marchés ne suffit pas

Sur les mêmes origines **par cible**, la grammaire entraînée sur les trois marchés réunis reste sous le modèle simple entraîné uniquement sur son propre marché dans les **six** comparaisons 2020/21.

| Cible (prochaine observation) | Simple propre 2020/21 | Mot entraîné sur les autres 2020/21 | Mot mutualisé 2020/21 |
|---|---:|---:|---:|
| S&P 500 | 52,73 / 48,77 % | 52,20 / 47,94 % | 52,10 / 44,71 % |
| Brent | 51,81 / 51,39 % | 48,10 / 46,91 % | 50,23 / 48,18 % |
| EUR/USD | 49,98 / 49,27 % | 53,15 / 45,16 % | 48,93 / 44,40 % |

Le modèle FX transféré des deux autres marchés paraît meilleur en 2020 mais ne tient pas en 2021 ; son IC95 mensuel d'écart en 2020 inclut zéro. Tous les IC des mots mutualisés comparés à la base propre incluent zéro, donc pas de preuve générale contre le transfert : sur cette grammaire, rien de stable ne compense la perte de spécificité. L'entraînement cache des dates communes, mais elles ne sont jamais présentées comme des observations indépendantes agrégées. 736/763/746 observations TRAIN selon le marché. Données de clôtures datées, garde sept jours, sans imputation. Rejeu `python check.py SP500_CSV BRENT_CSV EUR_CSV` à un fil. Pas de BTC, de prix redistribués ni de réserve ouverte.