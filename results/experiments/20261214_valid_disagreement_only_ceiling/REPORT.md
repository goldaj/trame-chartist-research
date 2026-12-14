# VALID — aucune politique fondée sur le seul motif de désaccord ne bat le repère

Dérivation exacte à partir des [agrégats du routeur par origine](../20261214_valid_per_origin_disagreement_router/metrics.json), sans relancer les backtests. Soient A et B les deux experts, M le vote majoritaire entre les deux experts et la référence R. En décision binaire, M ne diffère de R que si les deux experts contredisent R. Sur les trois masques disjoints, les écarts de précision équilibrée si l’on bascule sur le vote opposé sont donc A−M, B−M et M−R. Même décomposition pour les nombres de réparations et de dégâts.

| Situation connue à l’origine | H+1 réparations / dégâts | H+1 delta (points) | J+1 réparations / dégâts | J+1 delta (points) |
|---|---:|---:|---:|---:|
| A seul s’oppose | 3 123 / 4 157 | −4,448 | 105 / 193 | −2,081 |
| B seul s’oppose | 2 507 / 3 102 | −1,873 | 177 / 193 | −1,417 |
| A et B s’opposent | 2 633 / 2 884 | −1,328 | 63 / 77 | −1,633 |

Les huit choix possibles de tenir ou renverser R dans chaque motif sont dominés par le repli intégral sur R, même choisis à l’aveugle de la chronologie **après** estimation des performances. L’optimum rétrospectif de ce tableau restreint est donc **55,964 % H+1 et 55,062 % J+1**, sur 2019–2021. Aucun rythme n’est imposé : deux origines consécutives peuvent suivre des motifs et décisions différents. Ce plafond ne concerne pas un routeur qui voit, par exemple, le signe même de R, la marge au seuil, la fraîcheur ou le contexte de marché. Il ne concerne pas non plus un décideur qui connaît la réponse de chaque origine.

**Suite :** fixer d’abord une partition frugale motif × signe de R × marge accessible à l’origine, et mesurer son plafond par cellules avant un nouvel ajustement. Toute sélection est exploratoire et n’utilise pas la réserve 2022–26.
