# GRAM — Enlever une variation peut faire disparaître environ la moitié des accélérations

Le plus petit contraste après retrait d’un terme dans chaque groupe est obtenu en retirant **le plus grand carré du groupe récent et le plus petit de l’ancien**. Pour le plus grand contraste on inverse les choix. Raison : les dénominateurs après retrait sont fixes et les choix indépendants. Cette enveloppe exige seulement deux minima, deux maxima et deux sommes, au lieu de tous les couples possibles. Le code retombe exactement sur les 26 244 contrôles jouets.

| Dix ans nominal, source seule | 2020 | 2021 avant le 6 décembre |
|---|---:|---:|
| Séances de fin de fenêtre | 251 | 232 |
| Accélération sur 5 contre 20 séances | 103 | 111 |
| Accélération conservée sous tout retrait | **53** | **54** |
| Accélération sensible au retrait choisi | 50 (48,5 %) | 57 (51,4 %) |

Ce résultat diagnostique la fragilité de la mesure et suggère un token de confiance « stable / ambigu ». Il ne démontre ni erreur dans les taux publiés, ni gain de prédiction. On retire un carré déjà calculé ; enlever une cotation brute changerait deux variations et exigerait un autre test. Source et coupure comme [le pilote de l’amplitude Treasury](../20261216_d1_nominal_yield_realized_energy_gate/REPORT.md), utilisé seulement comme référence de transformation, sans cible BTC. Rejeu `PYTHONPATH=. python check.py`.
