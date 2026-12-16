# H+1 — Le budget de mouvement adaptatif ne corrige pas CUT
Le parseur ferme les segments par mouvement, pas toutes les quatre heures ; aucun token déjà fermé ne change lorsqu'on ajoute le reste de l'historique (contrôle au 1er janvier 2020). La cible reste toujours l'heure suivante. Même TRAIN (8 760 heures en 2017) et mêmes **17 519 heures par lot** que les essais précédents.

| Bras en ligne | 2018–19 | 2020–21 |
|---|---:|---:|
| CUT intact | **57,27 %** | **55,31 %** |
| Référence ratio × côté de CUT | 57,00 % | 55,09 % |
| Budget adapté au token précédent | 56,99 % | 54,75 % |
| Budget adapté, sans le signe du token | 57,16 % | 54,79 % |
| Budget fixe de mouvement | 56,77 % | 54,97 % |
| Groupes de quatre heures | 56,95 % | 55,06 % |

Le budget adaptatif change **1 138** puis **1 575** décisions, dont **547/591** et **750/825** corrections/nouvelles erreurs. Les durées médiane et 90e centile sont 4 et 7 heures sur le corpus du parseur (4 et 4 pour l'horloge fixe). L'intervalle de différence directionnelle 2020–21 est **−1,04 à −0,08 point** ; le Brier ne s’améliore pas. Ne pas confondre une frontière dynamique causalement valide avec une amélioration de direction. Aucune réserve ni prévision par cas publiée.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Résultats et témoins](results.json).
