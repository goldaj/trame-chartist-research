# D1-216 — BRIDGEBEND : la courbure ne bat pas TWIN

Le token décrit la courbure locale de la journée à des rayons d'une, deux et quatre heures, en comparant le point milieu aux extrémités. Les témoins suppriment la magnitude ou déplacent la phase.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN gelé | 54,5206 % | 0,247736 | — |
| BRIDGEBEND | 54,1899 % | 0,247734 | 27 |
| Signes seuls | 53,8933 % | 0,247718 | 58 |
| Rendements tournés | 54,1476 % | 0,247735 | 31 |

−0,331 point vs TWIN, IC95 % apparié [−0,885 ; +0,203]. Une année sur cinq devant TWIN, malgré cinq devant le contrôle signe, dont l'écart groupé reste incertain. Seules 27 décisions changent. Le signe seul a un Brier légèrement meilleur, mais pas de gain directionnel.

1 826 clôtures 2017–21 ; fixtures amplitude, rotation, plat, futur, échelle et trou ; deux exécutions identiques. Protocole `601bf493b578d01685ab936609bf01e8cfe6bfbe`. Code `research/s3r_d1/bridgebend_d1_216.py` ; `python -m research.s3r_d1.bridgebend_d1_216 --out daily216`. [Métriques](metrics.json). Réserves intactes et aucun ordre.
