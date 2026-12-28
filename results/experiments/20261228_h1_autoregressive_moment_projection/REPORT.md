# Projection autorégressive des signes observés — H+1
Protocole 12b3f0e93099ba67f47fc94667d1752979e92c99. 254 fixtures, Toeplitz PSD et inversion de signe validées, 8749 TRAIN, deux DEV 1453 heures, 7 ajustements/replays et 14 évaluations.
 
| Bras | Août–sept. BA | Nov.–déc. BA | Changements vs LAST | NLL août–sept. | NLL nov.–déc. |
|---|---:|---:|---:|---:|---:|
| LAST | 54,907 % | 57,060 % | 0/0 | 0.6886583 | 0.6832966 |
| AR1 | 54,907 % | 57,060 % | 0/0 | 0.6885500 | 0.6833869 |
| AR3 | 54,907 % | 57,060 % | 0/0 | 0.6883891 | 0.6831074 |
| AR8 | 54,907 % | 57,060 % | 0/0 | 0.6889871 | 0.6835274 |
| BAL3 | 54,907 % | 57,060 % | 0/0 | 0.6883826 | 0.6831014 |
| BAL8 | 54,907 % | 57,060 % | 0/0 | 0.6889965 | 0.6835462 |
| AR8-REV | 51,529 % | 53,827 % | 715/709 | 0.6983477 | 0.6931016 |

**Conclusion.** AR1/AR3/AR8 et BAL3/BAL8 reproduisent exactement LAST dans les deux DEV ; la mémoire plus longue des covariances n'est pas suffisante pour franchir le seuil de décision. AR3 et BAL3 réduisent légèrement NLL dans les deux fenêtres ; AR8 et BAL8 la dégradent. L'inversion de l'ordre des coefficients AR8-REV change 715/709 décisions, BA51,529/53,827 %, et perd 49/47 décisions nettes (bornes−6,606/−6,191 pp). L'ordre dans la projection a un effet, mais ajouter des retards à la décision locale ne donne pas de gain directionnel. Cela prolonge le diagnostic OBS2, sans assimiler régression linéaire et HMM ni réfuter toute mémoire plus longue. Aucun 60 % confirmé, aucun retuning.
 
Agrégats par classe et NLL dans metrics.json. Reproduire `python run.py <dir2018H1> <dir2018Q3> <dir2018Q4> <dir2019>` avec fichiers JSON natifs SHA-256 épinglés. Recherche personnelle historique uniquement, aucune donnée brute, décision individuelle, seuil ou poids ajustés publiés ; CUT gelé non apparié, réserve fermée.
