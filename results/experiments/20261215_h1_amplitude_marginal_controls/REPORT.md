# H+1 — Le gain d’amplitude tient sans connaître ni même modéliser le sens

| Amplitude marginale : moyenne des quatre Brier | 2018–19 | 2020–21 |
|---|---:|---:|
| Fréquence roulante sans le sens | 0,17810 | 0,19531 |
| Contextes roulants, avec mélange des probabilités CUT | 0,16944 | **0,19120** |
| Même contexte roulant, sans utiliser le sens | **0,16937** | 0,19121 |

Sur les mêmes 17 520 heures par lot et seuils TRAIN, le gain du contexte sans sens est de **0,00873 et 0,00411** (environ **4,9 % et 2,1 % de perte en moins** que la fréquence simple ; IC mensuels absolus [+0,00549 ; +0,01247] et [+0,00202 ; +0,00645]). Le mélange avec le sens n'ajoute pas de gain : très légèrement moins bon sur le premier lot et équivalent dans la limite de l’intervalle sur le second. Le contexte mis à jour bat aussi le contexte figé sur les deux lots dans le bras conditionné au sens. Le token complet du pilote se reproduit à l'identique, mais aucun de ces constats ne signifie une meilleure prévision de direction.

Cette combinaison permet donc de privilégier le décodeur plus simple quand l'objectif est seulement l'amplitude à H+1. Aucun score hors réserve indépendant ; pas de retouche du modèle CUT. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
