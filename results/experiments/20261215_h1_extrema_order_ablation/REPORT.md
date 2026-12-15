# BTC H+1 : ordre sans largeur ni date

OHLC et CUT reproduits, 8 760 puis 8 759 origines. L’ordre certifié ne contredit jamais l’ordre exact quand il est défini. Au moins un des trois slots diffère dans 1 408 puis 802 origines parce que le certificat est indéterminé. L’indétermination est encodée par zéro dans ce bras, sans repli de la décision vers un autre modèle ; elle concerne les trois slots dans 3 puis 1 cas.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| OHLC | 56,637 % | 53,199 % |
| Ordres exacts seuls | 56,551 % | 53,453 % |
| Ordres certifiés seuls | 56,493 % | 53,521 % |
| Rotation | 56,314 % | 53,313 % |
| Ordres certifiés avec largeurs, essai précédent | 56,460 % | 53,499 % |

Retirer les largeurs gagne +0,033 et +0,023 point par rapport à l’essai précédent, insuffisant pour battre le repère. Contre CUT, IC95 mensuels du certificat seul [−0,783 ; +0,144] puis [−0,796 ; +0,237] points. La certification reste une propriété du descripteur, sans hausse prédictive confirmée. Réserve fermée.
