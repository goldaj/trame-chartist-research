# Volatilité S&P 500 à 9 jours et 3 mois : ne pas antidater la cotation

[Protocole](PROTOCOL.md) · [Code](check.py). Le [lancement Cboe de VXST, aujourd'hui VIX9D](https://ir.cboe.com/news/news-details/2013/CBOE-Introduces-Short-Term-Volatility-Index-10-01-2013/default.aspx) date du 1er octobre 2013 et prévoyait d'abord une diffusion de clôture à 15 h 15 Chicago. La [méthodologie Cboe](https://cdn.cboe.com/resources/indices/governance/Volatility_Index_Methodology_Selected_SPX_Target_Expected_Volatility_Term_Indices.pdf#page=10) distingue première valeur historique et lancement. Les **690 séances appariées avant notre seuil conservateur du 2 octobre 2013** ne doivent pas apparaître comme index 9 jours connu en temps réel à l'époque.

| Série source | Valeurs utilisables dans le fichier pré-2022 (avant filtre historique) | Empreinte du préfixe de lignes |
|---|---:|---|
| [Cboe daily VIX9D](https://www.cboe.com/tradable_products/vix/vix_historical_data) | 2 768 | 1b6f3cfe10aea3dff448fdf46c4c1cca06d70fa5b46c56e95b046e62239cbd49 |
| [FRED VXVCLS, calculé par Cboe](https://fred.stlouisfed.org/series/VXVCLS) | 2 769 | 87bd9bcbf391c2b824a1d32e79e6f7112ed0ee291313a4e8f55078b11ce7d784 |

**2 078 séances communes** du 2 octobre 2013 au 31 décembre 2021 ; le niveau implicite 9 jours est sous le 3 mois dans **1 797 cas (86,48 %)**. Il s’agit d’une pente d’indices de volatilité implicite d’options S&P 500, pas de prix de contrats VIX. L'asymétrie oblige à contrôler couverture et fréquence d’inversion et n’implique aucune direction BTC. Vérifier la concordance entre clôture Cboe et disponibilité de la série 3 mois avant un pilote ; garde proposée au minuit UTC suivant. Ne pas traiter des lectures horaires répétées comme de nouvelles séances et ne pas combler les jours fermés. Aucun label, score ou valeur de la réserve lu, aucune série source redistribuée (Cboe / FRED).

Rejeu : `python results/experiments/20261212_world_vix_term_launch_gate/check.py`.