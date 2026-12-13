# GRAM — la même moyenne et la même corrélation peuvent cacher un signe opposé

[Protocole préalable](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json) · [Rejeu DAYFACTOR](../20261209_s3r_d1_dayfactor/REPORT.md)

**120 couplages synthétiques**, 21 valeurs de covariance ; dans **16/21** groupes, la probabilité d'un signe quotidien positif varie sans changer ni les distributions des deux demi-journées ni leur covariance.

| Même distribution de chaque demi-journée | Corrélation | Rendement total moyen / variance | P(total > 0) |
|---|---:|---:|---:|
| Sommes −1, −1, −1, −1, +9 | 0 | 1 / 16 | **20 %** |
| Sommes −7, +3, +3, +3, +3 | 0 | 1 / 16 | **80 %** |
| Mélange des deux à parts égales | 0 | 1 / 16 | **50 %** |

Additionner deux bonnes prévisions moyennes ne suffit donc pas pour classer le signe. Pas plus que d'ajouter une corrélation générale. Ce résultat suggère un autre test que répliquer DAYFACTOR : **prédire la distribution conjointe** des deux demi-journées, puis tester le signe contre un témoin qui maintient les distributions marginales mais les découple. Avant marché, qualifier la couverture et le budget de paramètres ; garder la cible clôture à clôture identique. Ce test n'apporte encore aucun signal BTC. Deux énumérations exactes, aucune donnée ou réserve.