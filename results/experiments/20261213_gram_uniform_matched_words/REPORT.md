# GRAM · Mélanger les successeurs ne tire pas uniformément les séquences

[Protocole avant analyse](PROTOCOL.md) · [Code](check.py). **6 561 mots**, **1 578 classes** par extrémités et transitions dirigées. Pour chaque classe, parcourir tous les rangs redonne chacun des mots une seule fois. À chaque étape, une transition vers (v) reçoit autant de rangs que de complétions après (v) : les probabilités se télescopent jusqu'à (1/N) pour chaque mot. Les transitions parallèles restent indiscernables.

Le [témoin antérieur](../20261213_d1_loop_euler_witness/REPORT.md), basé sur des listes de successeurs mélangées, atteint tous les mots dans ce banc mais n'est **pas uniforme dans 615 classes** (39,0 %), regroupant 3 624 mots (55,2 %). Distance de variation totale moyenne pondérée par mot : **9,50 %** ; maximum **22,22 %**. Dans cette classe de neuf mots, une séquence sort avec probabilité **1/24**, une autre **1/4**, au lieu de **1/9** chacune.

**Décision.** Utiliser le tirage par rang pour un futur contrôle d'ordre qui repose sur une distribution uniforme, et rappeler que l'uniformité sur les mots ne donne pas l'uniformité sur leurs résumés. Cela ne renverse ni ne revalide le test BTC précédent, dont le témoin était explicitement non garanti uniforme. Banc synthétique seulement ; aucun fit ni score.
