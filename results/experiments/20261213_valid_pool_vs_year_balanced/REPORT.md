# VALID · Un gain chaque année n’implique pas un gain groupé

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/commit/d27d9bf649a1ac8ee079d684d5c084e7757827ce) · [Code](check.py). Deux rejeux identiques, aucun ajustement.

Sur **1 826 jours 2017–2021**, TWIN donne **54,521 %** en groupant les rappels sur tout le lot, mais **54,055 %** en moyennant les cinq précisions équilibrées annuelles à poids égaux. Le premier chiffre reste le repère du projet ; le second répond à une autre question. Même archive, mêmes décisions, seuil strict par pli et même horloge.

Le cas synthétique explique le risque : dans chacune de deux années, le candidat améliore le rappel minoritaire de 10 points et détériore le majoritaire de 9 points. La composition s’inverse d’une année à l’autre (900/100 puis 100/900). Il gagne **+0,5 point dans chaque année**, mais perd **−7,1 points sur le lot groupé**. Le lot entier a pourtant autant de hausses que de non-hausses. Ce cas extrême n’est pas reproduit sur BTC ; il démontre seulement que le signe n’est pas garanti en changeant d’estimateur.

La BA groupée donne à chaque cellule année–classe le poids n(année,classe)/[2 n(classe)]. La moyenne des années met 1/(2 × nombre d’années) partout. Si tous les gains de rappel par cellule sont bornés en valeur absolue à trois points, l’écart entre **deux estimations du gain** est au plus le total absolu des différences de poids multiplié par trois points : **0,228 point** sur ce masque historique de TWIN. La borne ne s’applique ni à l’écart entre les deux scores bruts du repère, ni à un autre masque ou à des deltas supérieurs à trois points.

Règle pratique : fixer d’avance l’estimateur principal, comparer sur le **même lot** et utiliser les scores annuels et les rappels par classe comme diagnostics. Si chaque rappel par classe s’améliore dans chaque année, des poids positifs ne peuvent pas inverser le signe ; « chaque BA annuelle augmente » seul ne suffit pas. Aucun score candidat, aucun prix, aucun cas exporté, réserve fermée.
