# BTC H+1 : le gain de l’écart de prime non orienté ne se reproduit pas

[Protocole](PROTOCOL.md) · [Collecteur](fetch.py) · [Code](run.py) · [Agrégats et SHA-256](metrics.json)

Le modèle non orienté gagne **+0,278 point** sur **1 476 heures nouvelles** : **52,013 % contre 51,735 %** pour CUT (69 corrections, 64 nouvelles erreurs). Mais il fait **moins bien en janvier** que CUT et que le modèle utilisant des données retardées. L’intervalle apparié par semaines du gain cumulé est **[−0,831 ; +1,509] points**. Le critère de réplication n’est donc pas atteint.

| Prévision H+1 | Janvier 2021 (738 h) | Août 2021 (738 h) | Ensemble |
|---|---:|---:|---:|
| CUT | 52,161 % | 51,303 % | 51,735 % |
| Amplitude et moyenne des primes | 51,883 % | 52,054 % | 52,013 % |
| Même modèle, entrées retardées de deux heures | 52,126 % | 51,538 % | 51,871 % |

Les empreintes des 12 archives TRAIN sont identiques à celles du [premier essai](../20261216_trame_h1_cross_collateral_basis/REPORT.md), et les **2 178 origines d’apprentissage** sont reconstituées par le même code. Le modèle garde les quatre variables, le même ajustement et le seuil strict de CUT ; le témoin reçoit les mêmes coefficients. Les 8 archives supplémentaires passent le contrôle d’intégrité ; les scores sont obtenus sur la même intersection et aucun mois du premier MONITOR n’est réutilisé.

Ce résultat tempère le +0,796 point initial et ne justifie pas de réglage supplémentaire sur les deux lots. La réserve 2022–2026 reste fermée et aucune conclusion de trading n’est tirée.