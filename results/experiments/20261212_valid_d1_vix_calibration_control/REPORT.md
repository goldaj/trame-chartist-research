# Le faible gain J+1 de la pente VIX n’est pas établi contre la calibration seule

[Protocole](PROTOCOL.md) · [Code](check.py) · [Pilote gelé](../20261212_d1_vix_open_episode/REPORT.md). Sur **786 jours**, comparer directement la pente VIX fraîche au témoin qui ajuste TWIN dans les mêmes conditions sans VIX : **56,633 % contre 56,001 %**, écart **+0,632 point**, intervalle apparié mensuel **[−0,872 ; +2,240]**. 28 décisions réparées et 25 détériorées par rapport à ce témoin. Brier −0,000091, intervalle [−0,001185 ; +0,000968]. Retirer 2019 suffit à obtenir un écart brut négatif (−0,057 point) ; les trois autres retraits restent positifs.

Le petit écart ne prouve pas une information exploitable au-delà de la calibration. Aucun nouvel ajustement, promotion, réserve ou hypothèse de rendement.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_valid_d1_vix_calibration_control/check.py PILOTE_J1 GRAMMAIRE_VIX PRÉFIXE_CBOE`.