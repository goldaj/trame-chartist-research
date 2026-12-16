# GRAM — Un petit alphabet rythmique préserve l'essentiel de la phase
Apprentissage du dictionnaire sur des phrases à intervalles 1/2/4/8 ; évaluation sur 4 096 autres phrases aux intervalles 1/2/3/5, sans réajustement. On reconstruit deux propriétés **déjà visibles** dans la forme, pas un événement futur.

| Esquisse | Codes appris | Étiquettes reconstruites | Si tournée d'un cran |
|---|---:|---:|---:|
| Pic, extrémités, demi-médianes | 18 | 65,21 % | 43,12 % |
| Barycentre, extrémités, demi-médianes | 27 | 65,33 % | 43,63 % |
| Barycentre, demi-médianes, statut du dernier intervalle | 25 | **75,59 %** | **48,61 %** |
| Étiquette majoritaire seule | 1 | 28,78 % | inchangé |

L'esquisse de 25 codes ne rencontre que cinq formes de test sans code déjà appris. Multiplier le tempo par trois ne change aucune des signatures testées. Cette invariance ne permet pas de supprimer la phase : le témoin de rotation perd près de 27 points sur le meilleur résumé. Pour la prochaine étape réelle, construire le même type de petit alphabet à partir de délais entre événements effectivement observés, puis vérifier un gain sur la cible H+1 fixe et contre une entrée déphasée. Rien ici n'est un score de prévision du BTC ; aucune réserve lue.

[Protocole avant calcul](PROTOCOL.md) · [Code](check.js) · [Décomptes](results.json).
