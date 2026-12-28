# Factorisation du prochain token J+1 : la dominance du corps est presque toujours la classe majoritaire

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). 48 évaluations causales et six oracles non causaux, 729 fixtures de loi totale. Les groupe futurs ne sont utilisés qu'en étiquettes TRAIN, en diagnostic de qualité et pour ORACLE-GROUP. Dictionnaires directs et mélanges de mêmes dates, réserve fermée.

| Fenêtre | LAST | REL-DIRECT | FULL-DIRECT | MIX-LAST | MIX-REL | MIX-FULL | MIX-LAG | ORACLE-GROUP (non causal) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 50,141 % | 50,141 % | 44,059 % | 44,059 % | 44,059 % | 44,059 % | 44,923 % |
| 2016 | 53,068 % | 48,828 % | 49,066 % | 53,068 % | 50,778 % | 53,013 % | 49,093 % | 51,126 % |
| 2017 | 46,597 % | 49,620 % | 51,020 % | 46,597 % | 46,597 % | 46,597 % | 46,597 % | 51,689 % |
| 2018 | 55,632 % | 52,913 % | 54,014 % | 55,632 % | 47,087 % | 47,087 % | 48,183 % | 50,269 % |
| 2019 | 51,005 % | 53,176 % | 50,538 % | 51,005 % | 51,005 % | 51,005 % | 51,005 % | 49,734 % |
| 2020–21 | 57,362 % | 49,313 % | 53,220 % | 57,362 % | 57,362 % | 57,362 % | 57,362 % | 49,623 % |

2020/21 : 2 918 TRAIN, groupes corps/égalité/gap dominant 2 843/26/49 en TRAIN puis 728/0/3 en DEV. Tous les modèles de groupe top1 = 99,590 %, exactement le taux majoritaire. MIX-FULL améliore NLL groupe pondéré 0,034669 vs 0,042982 pour MIX-LAST, mais **les quatre mélanges causaux ont exactement les 731 décisions de LAST (57,362 %)**. Le témoin à gap retardé améliore légèrement davantage NLL groupe 0,034446. ORACLE-GROUP atteint seulement 49,623 % même avec le vrai G futur, 399 changements, −21 corrects nets, borne −10,933 pp. Ce n'est pas le plafond de la direction connaissant G : c'est la conditionnelle figée apprise sur TRAIN ; même le groupe très fréquent peut faire basculer une règle proche de l'égalité, et le nombre de cas rares n'est pas égal au nombre de bascules. En 2017, FULL-DIRECT 51,020 % vs LAST 46,597 %, +15 net et borne +0,228 pp ; 2020/21 53,220 %, −40 net. Pas de transport.

L'amorce commune plus courte (3) change le TRAIN et l'orientation de LAST en 2018 par rapport aux précédents pilotes d'amorce 19 : tous les bras sont appariés ici, ne pas comparer sans alignement. La classe majoritaire presque parfaite n'est pas une prédiction directionnelle. Ni nouvelle sélection ni promotion. Réserve 2022–2026 fermée, références historiques CUT/TWIN descriptives non appariées.
