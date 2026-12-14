# VALID : la densité de vote ne retrouve pas le plafond de l’oracle

Sur les 354 mêmes jours J+1, on regroupe six experts en quatre familles. Parmi les 331 jours où une alternative à TWIN existe, l’oracle peut choisir les réparations. Le vote, lui, ne le peut pas :

| Familles qui s’écartent de TWIN (quorum minimal) | Jours modifiés | Réparations | Dégâts | Score équilibré |
|---|---:|---:|---:|---:|
| 1 | 331 | 144 | 187 | 44,033 % |
| 2 | 243 | 110 | 133 | 49,808 % |
| 3 | 97 | 40 | 57 | 51,437 % |
| 4 | 17 | 10 | 7 | 57,098 % |

TWIN seul : **56,255 %**. Majorité brute des six bras : **54,770 %** (17 réparations et 22 dégâts). L'unanimité paraît moins risquée, mais le seul résultat au-dessus de TWIN change 17 jours et ne constitue pas un seuil validé. Le signal n’est pas monotone : exactement deux familles réparent 70/146, exactement trois en réparent seulement 30/80. Ne pas sélectionner un quorum après observation du score. Les 23 jours sans désaccord laissent 11 erreurs communes. Rejeu avec les mêmes arguments que [le menu précédent](../20261214_valid_d1_oracle_dislocation_increment/REPORT.md). Réserve fermée.