# H+1 — Une petite correction de change ne suffit pas à sauver le bras or/compensation

[Protocole](PROTOCOL.md) 2d6f2ee. Rejeu du [pilote](../20261212_h1_gold_inflation_compensation/REPORT.md), présent script et précontrôle UTC ; 8 701 heures appariées, même décodeur et seuil. À chaque ligne la contribution de l'or à logit est affine du log-retour puisque ΔC est fixe, puis écrêtage et expit sont monotones ; les deux extrémités suffisent à détecter toutes les bascules possibles.

| Stress hypothétique sur le facteur or | Décisions basculables | Pire BA possible | Meilleure BA possible |
|---|---:|---:|---:|
| ±2 pb | 6 | 53,605 % | 53,674 % |
| ±5 pb | 16 | 53,548 % | 53,731 % |
| ±10 pb | 29 | 53,479 % | 53,811 % |

Le repère CUT vaut 53,770 %, la version or sans perturbation 53,628 %. À ±5 pb même l'oracle ponctuel reste sous CUT ; à ±10 pb il peut le dépasser d'à peine 0,042 point. Ces valeurs n'estiment pas l'amplitude vraie du change : aucun taux de conversion n'est imputé, et l'oracle peut choisir une correction différente par ligne en voyant le résultat. Des déviations plus fortes ou un entraînement retranscrit correctement pourraient faire autrement ; pas de décision de trading. Agrégats Binance pour recherche non commerciale [CC BY-NC-SA 4.0](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Réserve fermée.
