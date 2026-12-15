# D1 · Le triangle des quotes ETH ne relève pas la direction du BTC

Trois paires natives Bitstamp, observations dégagées à minuit UTC avec au moins une journée de garde. **1 457** origines jointes sur **1 826** cibles, 372 désaccords directionnels ETH/USD et ETH/BTC. Résidu absolu des rendements entre paires : médiane 13,3 pb, P90 36,9 pb, P99 68,7 pb. Ce n'est pas un profit d’arbitrage : les dernières transactions et leurs horloges peuvent différer, même à fin de bougie commune.

| Bras | Précision équilibrée | Réparées / dégradées |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Disponibilité seule | 53,188 % | 53 / 88 |
| Disponibilité + variation native BTC/USD | 53,188 % | 53 / 88 |
| Variations ETH + désaccord | 53,129 % | 58 / 95 |
| Résidu triangulaire | 52,705 % | 56 / 101 |
| Résidu retardé d’un jour additionnel | 52,747 % | 62 / 107 |

Le modèle résiduel perd 1,816 point contre TWIN (IC95 mensuel [−3,195 ; −0,655]) et fait moins bien que son propre témoin d’indisponibilité. Une part importante de la détérioration vient de la couverture qui change selon les années : le masque seul déplace beaucoup de décisions. Brier du bras résiduel 0,247818 vs TWIN 0,247736. Contrôles de mutation future, dates UTC et mêmes sorties TWIN vérifiés ; pas de prix révisé assimilé à une observation de régime ni de changement de la cohorte. Aucun ajustement après test.

Rejouer au sein du corpus `PYTHONPATH=. python check.py répertoire-ETHBTC répertoire-ETHUSD`, un fil CPU. Les métriques et empreintes seules sont publiées, réserve fermée.
