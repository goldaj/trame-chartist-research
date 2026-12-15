# J+1 : lisser les dates de quasi-extrême

Support identique de 1 826 jours, minute zéro et fixtures de stabilité vérifiées. TWIN et dates exactes reproduits. Pour chaque bloc de 24 heures closes, remplacer la date du haut/bas par le barycentre temporel des bougies à 5 points de base du maximum/minimum. Le témoin circulaire décale de huit heures avant le même calcul.

| Bras | BA | Réparations / dégâts contre TWIN |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| OHLC | 54,410 % | 0 / 2 |
| Dates exactes | 54,275 % | 44 / 49 |
| Dates moyennes | 54,419 % | 41 / 43 |
| Dates moyennes tournées | 53,766 % | 60 / 74 |

Le lissage atténue le recul sans faire mieux que TWIN : −0,102 point, IC95 mensuel [−1,010 ; +0,793]. Le Brier est de 0,247832 contre 0,247736 pour TWIN. La stabilité structurelle ne suffit pas pour obtenir un signal. Réserve fermée ; pas de promotion.
