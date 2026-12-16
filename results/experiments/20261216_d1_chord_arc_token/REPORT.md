# D1 — Découpage en arcs autour de la droite du jour

**Pas de gain directionnel répété.** La segmentation sépare une bougie en excursions au-dessus ou au-dessous de sa trajectoire ouverture–clôture. La vraie direction de lecture ne fait pas mieux que TWIN, et le témoin miroir est meilleur en 2020.

| Bras | 2020 direction | 2021 direction | 2020 Brier ↓ | 2021 Brier ↓ |
|---|---:|---:|---:|---:|
| TWIN | 56,652 % | **55,698 %** | 0,243257 | **0,249911** |
| Déplacement seul | 57,765 % | 51,751 % | **0,240351** | 0,251943 |
| Arcs chronologiques | 54,776 % | 55,508 % | 0,244085 | 0,252480 |
| Arcs en miroir | **58,844 %** | 50,161 % | 0,240487 | 0,254832 |

Sur 366/365 mêmes origines BTC, le miroir change le token sur **274/261**. En lecture chronologique, **28 réparations/37 dégradations** puis **29/29**. L’écart de précision équilibrée contre le miroir est de −4,068 points en 2020 (intervalle par mois [−7,410 ; −1,032]) puis +5,348 points en 2021 ([−1,015 ; +13,108]). Le découpage modifie fortement le symbole, pas sa fiabilité.

Le marqueur UTC, la fixture d’ordre, l’invariance et la garde du décodeur après clôture passent. Un arc n’est figé qu’à la clôture du jour utilisé : ce n’est pas un parseur M1/H1 append-only. Aucune réserve ni ajustement rétrospectif des paramètres.

Rejouer depuis la racine à partir du décodeur D1 et du loader épinglés dans le [test pression](../20261216_valid_j1_four_exogenous_gate_fusion/REPORT.md) : `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`. 
