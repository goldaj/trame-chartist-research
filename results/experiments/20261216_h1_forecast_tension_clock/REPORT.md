# H1 — Retour des votes à zéro : pas de gain sur les décisions de CUT

| Bras | 2020 | 2021 |
|---|---:|---:|
| CUT local | **56,830 %** | **53,807 %** |
| Signe de la somme des marges normalisées | 56,218 % | 53,622 % |
| Coupure à l’annulation de la marge cumulée | 56,049 % | 53,550 % |
| Même coupure, trajectoire tournée | 55,964 % | 53,640 % |

La coupure change le token par rapport à la somme sur 1 370 / 1 350 origines. Elle déclenche 252/638 corrections et 319/661 erreurs nouvelles. Son Brier n’améliore pas CUT (0,244685 / 0,248302 contre 0,244244 / 0,248220). Le bras sans coupe améliore seulement le Brier descriptif 2021, sans gain de direction. Les probabilités horaires servent d'entrée, leurs réponses ne servent qu'à mettre ensuite à jour le correcteur fixe. Aucune réserve et aucune réécriture du passé. Commande : `PYTHONPATH=. python check.py frozen_parent.py frozen_loader.py`, [parents épinglés](../20261216_h1_eth_prewarm_90day/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Scores](results.json).
