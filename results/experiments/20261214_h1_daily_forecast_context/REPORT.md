# H+1 · La prévision quotidienne connue à minuit ne renforce pas CUT

Protocole préalable ff7bac5f353a53fb67bfa9bc89fc1b6b95d9a32e. 17 519 heures TRAIN, 26 256 appariées en MONITOR 2019–21, 23 replis sur 26 279. Les heures MONITOR réutilisent **1 095 éditions** TWIN. Aucun résultat J+1 n’est lu ; seulement la prévision émise au dernier minuit, déjà disponible à l’origine selon la convention des deux benchmarks. Accord des deux signes de prévision : 13 106 heures, presque pareil pour le témoin daté d’un jour (13 105).

| Bras | BA | Brier | Réparations / dégradations |
|---|---:|---:|---:|
| CUT d’origine | 55,964 % | 0,245204 | — |
| Âge seul ajouté | 55,865 % | 0,245258 | 102 / 128 |
| Prévision quotidienne actuelle | 55,722 % | 0,245119 | 819 / 882 |
| Prévision quotidienne précédente | 55,614 % | 0,245379 | 774 / 866 |

Delta du bras actuel vs CUT par blocs mensuels [−0,544 ; +0,041] pp et vs retard [−0,158 ; +0,378]. Brier légèrement meilleur, direction non améliorée. Le test inverse du routeur quotidien n’établit pas non plus de gain ; traiter la prévision de l'autre horizon comme un champ causal ne lui donne pas automatiquement de l’information nouvelle. Ni données réservées ni score unitaire publié.
