# VALID · Le gain contre permutation se concentre là où le certificat ne change pas

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/commit/cf358a0773b300d715490c50dabb8727e951e901) · [Code](check.py) · [Backtest source](../20261213_d1_contiguous_shock_certificate/REPORT.md). Rejoué deux fois à l’identique, 1 826 jours. Les deltas ci-dessous sont en **points de précision équilibrée sur tout le lot**. Les lignes sont des contributions additives, pas des BA calculées séparément.

| Deux champs du bras contigu vs permuté | Jours | Décisions contigu/permuté différentes | Contribution vs permuté | Contribution vs TWIN |
|---|---:|---:|---:|---:|
| Certificat signé différent | 263 | 51 | +0,026 | −0,220 |
| Certificat identique, marge différente | 1 563 | 46 | +0,822 | −0,254 |
| Les deux identiques | 0 | 0 | 0 | 0 |
| **Total** | **1 826** | **97** | **+0,847** | **−0,475** |

**97,0 % du gain nominal contre permutation** vient des jours où le certificat signé ne change pas. Ce n’est pas une preuve que la marge cause le gain : les deux modèles ont ajusté leurs coefficients séparément et l’IC du gain sur permutation inclut zéro. Mais la comparaison initiale n’étaye pas l’idée que **les nouvelles frontières du certificat** sont responsables du gain observé. Face à TWIN, les deux cellules contribuent négativement. Ne pas relancer un balayage de fenêtres sur ce lot. Ce résultat suggère surtout d’inclure une ablation « marge continue seule, découpage fixe » dans les futurs protocoles.

Rejouer au même environnement que le backtest, depuis la copie munie des données : `python /chemin/vers/check.py /chemin/vers/check-du-backtest.py --sha256 dc29c5fc9d2d45d2a96dfe16ae0a22f49537f04ebfe6f6cc58b1aa9b31347904`. Aucun prix ou cas publié, aucune ouverture de réserve.
