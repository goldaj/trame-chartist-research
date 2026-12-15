# GRAM : un témoin retourné peut laisser le token identique

La moyenne totale de la surprise de volume dépend seulement des sommes jour/veille : permuter la veille n'en change rien. Pour la coïncidence signée totale, la différence entre les deux phases dépend de la somme des produits **différence de signes entre demi-journées × différence de volume entre demi-journées** (au signe près selon la convention). Si les signes répètent exactement le profil de la première demi-journée, ou sont constants, la phase est invisible à ce champ. La permutation ne crée pas quatre versions indépendantes de la représentation.

Énumération exacte sur 8 positions : 65 536 couples corps/veille, dont 61 440 avec veille modifiée par rotation. Parmi ceux-là :
- 23 648 gardent la même coïncidence signée totale ;
- 13 824 gardent la même moyenne locale et 13 824 la même coïncidence locale (pas forcément les mêmes cas) ;
- 3 288 gardent exactement les quatre champs. Dans tous les 512 cas de direction de corps constante, la coïncidence totale reste identique.

Le test de marché [J+1 séparé](../20261215_d1_same_hour_volume_surprise/REPORT.md) a bien modifié la représentation sur toutes ses origines, mais cela ne rend pas les quatre différences indépendantes, ni la rotation meilleur modèle de base. Cette arithmétique discrète mesure des alias de conception, pas leur fréquence financière. [Protocole](PROTOCOL.md), [compteurs](metrics.json), rejeu `node check.js`.