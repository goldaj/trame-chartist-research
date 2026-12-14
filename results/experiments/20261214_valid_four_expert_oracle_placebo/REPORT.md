# VALID · Des choix au hasard battent le plafond oracle, sans battre les références

Sur les **mêmes 26 279 heures et 1 095 jours** 2019–21, comparer quatre experts réels à quatre votes tirés au hasard. Les tirages utilisent seulement la fréquence et la cooccurrence des votes dans WARM. L’oracle choisit après avoir vu chaque bonne réponse ; le témoin candidat fixe suit aveuglément le premier vote.

| Menu | Oracle H+1 | Oracle J+1 | Premier vote H+1 | Premier vote J+1 |
|---|---:|---:|---:|---:|
| Quatre experts réels | 89,226 % | 88,211 % | 50,189 % | 52,012 % |
| Signatures mélangées, médiane 256 simulations | **89,473 %** | **91,589 %** | 50,089 % | 50,039 % |
| Signes indépendants aux taux WARM, médiane | **90,239 %** | **90,486 %** | 50,109 % | 50,060 % |

Le placebo à signatures bat l’oracle réel **232/256** fois à H+1, **256/256** fois à J+1. Quantiles 5–95 % du plafond à signatures : **89,180–89,775 % H+1** et **90,356–92,981 % J+1**. Le taux de bascule possible change légèrement entre WARM et MONITOR (ex. J+1 signatures tirées 81,19 % médian vs 72,97 % effectivement), donc ce n’est pas un test de surperformance exactement apparié en couverture MONITOR. C’est un témoin de construction : des votes sans information peuvent produire un excellent plafond. Le plafond reste utile pour rejeter les menus trop peu diversifiés ; pour en retenir un, exiger un gain causal face à CUT/TWIN et un témoin de couverture comparable. Les quantiles de tirage ne sont pas un intervalle de performance hors période. Réserve fermée. `python run.py RACINE_ARTEFACTS REGISTRY_JSON MAP_JSON`.
