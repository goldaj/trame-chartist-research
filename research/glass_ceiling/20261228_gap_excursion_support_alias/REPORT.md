# Support exact du comblement d'écart d'ouverture

Protocole gelé `3ccf638c9ac75c79485803e964bde270d28792cc`. 7 425 configurations OHLC plus clôture précédente, 6 600 gaps non nuls. Aucun prix de marché.

## Identités

Pour gap positif, closefill = 1[C≤P] = 1−LAST, avec LAST=1[C>P]. Pour gap négatif, closefill=1[C≥P], donc égale LAST sauf égalité de clôture. Les 330 exceptions sont exactement les cas gap négatif et C=P ; aucune autre exception dans les 6 600 cas. Avec gap nul comme troisième état distinct, **GAPSIGN et CLOSEFILL sont des renommages bijectifs conditionnés au dernier signe**, hors ces égalités. Cette structure explique pourquoi les décodeurs peuvent donner le même vecteur, même si leurs codes bruts divergent ; elle n'établit pas l'effectif des égalités du marché.

Un comblement à clôture entraîne une contradiction du corps, une excursion opposée et un comblement intrabougie. Les autres implications sont fill⇒excursion et body⇒excursion. On observe 1 848 contradictions du corps différentes du comblement à clôture et 2 508 comblements intrabougie différents du comblement à clôture. Les quatre états non nuls de (excursion,fill,closefill) sont 000,100,110,111 ; le cas sans gap est séparé. Le prior JOINT à neuf cellules par signe a donc quatre cellules structurellement vides ; une correction future devrait projeter les masses si un gain justifiait une réévaluation, ce qui n'est pas le cas ici. Les six états du quadruplet avec body sont consignés dans les mesures.

Aucune fréquence réelle extrapolée, aucune nouvelle simulation, aucun fit. Ne pas relancer un modèle équivalent de GAPSIGN/CLOSEFILL sur les mêmes fenêtres. Réserve fermée.

[Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats synthétiques](metrics.json).
