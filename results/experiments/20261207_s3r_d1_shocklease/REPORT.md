# D1-339 · SHOCKLEASE : les chocs ouvrent des paires, sans amélioration établie

Le jour ne se découpe pas en fragments consécutifs : un choc ouvre une attente de quatre heures qu’un choc opposé peut solder. La même barre peut à la fois fermer une attente puis en ouvrir une autre. Le silence expire les attentes arrivées à terme ; un jeton encore ouvert à l’origine fournit son âge, pas sa durée finale. À taille égale, le témoin ferme plutôt sur un choc de même signe ; ses nombres d’ouvertures et de fermetures diffèrent, donc ce n’est pas un placebo parfaitement apparié. Le témoin sans paires garde les marges et la position temporelle signée des chocs.

| Bras | Précision directionnelle équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Fermeture opposée | 54,537 % | 0,247721 |
| Marges seules | 54,283 % | 0,247747 |
| Fermeture de même signe | 53,750 % | 0,247625 |

Le gain de précision de la fermeture opposée contre TWIN est de **+0,017 point**, intervalle mensuel apparié 95 % **[−1,244 ; +1,294] points**, après 134 décisions changées. La fermeture opposée bat en point estimé les marges seules (+0,254 pt) et le témoin de même signe (+0,788 pt), mais aucun intervalle ne sépare le candidat du témoin. En score probabiliste, le témoin de même signe reste devant. Aucun challenger qualifié.

Sur 1 706 des 1 826 origines où un ajustement était possible, il y a 2 266 fermetures de signe opposé sur 948 jours et 1 685 expirations. La fixture distingue fermeture, attente et expiration ; changer le futur et mettre l’unité des rendements à l’échelle ne changent pas les chocs passés. Deux exécutions identiques sur agrégats et prédictions privées. [Code](../../../research/token_grammar/shocklease_d1.py), [protocole figé](PROTOCOL.md), [agrégats](metrics.json). Réserve 2022–26 fermée.