# H+1 · Transmettre l’état ouvre des possibilités, mais ne détecte pas les erreurs

Sur **8 760 heures de 2021**, CUT fait **53,807 %**. Le correcteur entraîné sur le contraste des émissions avec ou sans état transmis obtient **53,683 %** (−0,124 point ; IC mensuel descriptif **[−0,409 ; +0,136]**). Il change **129 décisions**, dont **59 bonnes corrections et 70 dégradations**. Les trois têtes sont ajustées sur les mêmes **7 413 fenêtres** 2017–20, activables sur les mêmes 2 361 heures 2021, avec repli CUT ailleurs.

| Bras sur le masque commun | Précision équilibrée | Corrections / dégâts vs CUT |
|---|---:|---:|
| Trois premières impulsions récentes | 53,589 % | 51 / 70 |
| Contraste d’émissions avec transport | 53,683 % | 59 / 70 |
| Ordre ancien inversé à dates identiques | 53,910 % | 54 / 45 |

Le contraste de la vraie chronologie dépasse le témoin d'impulsions de **0,094 point**, intervalle recouvrant zéro, et perd **0,227 point** contre l'ordre ancien inversé. Ce dernier témoin ne bat pas CUT de façon établie (IC **[−0,137 ; +0,365]** point) et n'est pas promu. Le [plafond idéal de 66,126 %](../20261213_h1_decay_midpoint_state_budget/REPORT.md) ne représentait que la place disponible pour un correcteur : **1 079** erreurs étaient accessibles, la tête n'en répare que **59**. On ne crédite pas l'ordre de la grammaire d'un signal supplémentaire.

Les 2 361 activations et le score CUT de référence sont reproduits. Une vérification trop stricte supposait d'abord les cibles TRAIN sans trou ; le gel contient exactement un trou de 24 cibles le 25–26 avril 2020, identifié avant ajustement. La vérification a été corrigée pour contrôler ce trou et la continuité sur 2021, sans imputation ni changement du lot. Aucun accès à la réserve ni promotion. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
