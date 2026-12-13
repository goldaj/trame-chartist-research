# TIC : un signe incohérent dans le communiqué et deux millésimes non interchangeables

Prolongement du [contrôle composants/horloge](../20261213_world_tic_components_clock/REPORT.md), sans prix BTC ni ajustement. Deux vérifications : (1) un signe verbal doit concorder avec les identités arithmétiques de la table contemporaine ; (2) le même mois de référence doit conserver sa valeur initiale jusqu'à publication effective d'une nouvelle édition.

## Août 2021 : le signe se vérifie sans données d'aujourd'hui

Dans la [publication du 18 octobre, PDF officiel](https://home.treasury.gov/system/files/136/Press-notice-TIC-for-Oct-2021.pdf#page=3), le résumé décrit 60,9 Md$ de ventes nettes à long terme après ajustement, mais la **ligne 21 affiche +60,9**. Deux identités indépendantes du libellé narratif imposent le signe du tableau :

- L19 + L20 = +79,3 −18,4 = +60,9.
- L30 − L22 − L29 = +91,0 −44,6 −(−14,5) = +60,9. Avec −60,9, le total reconstitué serait −30,8 : **121,8 Md$ d'écart**.

La version [HTML](https://home.treasury.gov/news/press-releases/jy0414) présente la même contradiction. Le signe positif retenu dans le premier pilote reste donc correct ; un extracteur par prose inverserait cette composante. Conserver un indicateur d'incohérence prose/table ; si les deux identités échouent à la tolérance d'arrondi, mettre l'édition en quarantaine plutôt que choisir le signal qui arrange le backtest.

## Juin et juillet : transcrire les éditions, pas seulement la date du mois

Montants en Md$, chiffres des lignes 19 (non ajusté), 21 (ajusté) et 30 (total). Les dates suivantes sont des disponibilités conservatrices pour H+1, l'annonce officielle étant à [16 h New York](https://home.treasury.gov/data/treasury-international-capital-tic-system/release-dates-of-tic-data/) ; ici 20 h UTC, puis 21 h UTC pour la première origine entière strictement suivante.

| Référence | Édition | Première origine H+1 | L19 | L21 | L30 |
|---|---|---|---:|---:|---:|
| Juin | [16 août](https://home.treasury.gov/news/press-releases/jy0324) | 16 août 21 h UTC | 110,9 | 75,8 | 31,5 |
| Juin | [16 sept.](https://home.treasury.gov/news/press-releases/jy0360) | 16 sept. 21 h UTC | 110,9 | 76,9 | 32,0 |
| Juin | [18 oct.](https://home.treasury.gov/news/press-releases/jy0414) | 18 oct. 21 h UTC | 110,9 | 76,9 | 32,8 |
| Juillet | [16 sept.](https://home.treasury.gov/news/press-releases/jy0360) | 16 sept. 21 h UTC | 2,0 | −68,0 | 126,0 |
| Juillet | [18 oct.](https://home.treasury.gov/news/press-releases/jy0414) | 18 oct. 21 h UTC | 2,0 | −31,0 | 164,1 |

En juillet, utiliser l'édition d'octobre dès la première publication avance de **768 h** une correction de +37,0 sur le long terme ajusté et de +38,1 sur le total, sans modifier la série brute. En juin, la première révision est arrivée 744 h plus tard ; la ligne 19 reste identique alors que la ligne 30 est révisée deux fois. Pour J+1, première frontière UTC après chaque édition : 17 août, 17 septembre, 19 octobre. Conserver une édition comme un événement distinct ; les répétitions horaires d'une même valeur ne constituent pas de nouvelles observations.

La [note de septembre](https://home.treasury.gov/news/press-releases/jy0360) décrit séparément des révisions de **stocks** de juin ; ces valeurs ne deviennent pas des transactions TIC. L'[index officiel](https://home.treasury.gov/archives-of-tic-monthly-data-releases) identifie les deux ZIP historiques, mais un téléchargement d'appoint ne les a pas qualifiés (redirection puis délai dépassé). Les tableaux et PDF contemporains cités suffisent pour ce contrôle de **flux**, pas pour mesurer les révisions des stocks par pays. Pas de branchement au token monde avant séparation explicite entre valeur connue, âge et surprise de révision.
