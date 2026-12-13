# VALID · L’activité simple explique une partie de la représentation des boucles J+1

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **52 488 évaluations de préfixes synthétiques** et **1 826 jours réels** vérifient l’identité `transitions = fermetures + paliers dépilés + taille finale − 1`. Une transition non fermante ajoute un palier. Une fermeture en enlève et compte comme transition sans ajout. Les trois comptages contiennent donc l'activité brute, et non trois mesures libres une fois cette activité contrôlée.

L'inversion des symboles intérieurs conserve bien l'histogramme et les deux extrémités, mais **change le nombre de transitions sur 682/1 826 jours (37,35 %)**. La différence réel/inversé n’isole donc pas le rôle de l’ordre au-delà du nombre de changements de palier.

| Bras sur les mêmes jours | Précision équilibrée | Brier | Corrections / erreurs ajoutées |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — |
| Boucles originales (rejeu) | 52,307 % | 0,248202 | 93 / 139 |
| Inversion intérieure (rejeu) | 51,816 % | 0,248800 | 151 / 203 |
| Activité seule | 53,909 % | 0,247719 | 87 / 104 |
| Activité + fermetures + chemins dépilés + aire | 52,146 % | 0,248203 | 96 / 146 |

L’activité seule perd 0,61 point (IC blocs −2,24 à +0,93). Les variables structurelles ajoutées ne renversent pas le résultat ; la nouvelle base n'est pas orthogonale. Pour un prochain test de l’ordre, conditionner le nombre de transitions en plus de l’histogramme et des extrémités. Contrôles UTC et empreintes réussis ; réserve fermée, aucun prix ou cas publié.
