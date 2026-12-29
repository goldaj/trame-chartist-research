# J+1 · Plafond de verre : la bonne réponse est presque toujours minoritaire parmi les experts en désaccord

[Protocole avant calcul](CAPACITY_PROTOCOL.md) · [Code](capacity.js) · [Agrégats](capacity-metrics.json). Diagnostic du [routage en ligne](REPORT.md), sans nouveau prédicteur : 270/270 résultats reproduits intégralement, mêmes 26 825 fixtures, 116 préfixes des caractéristiques et 504 contrôles causaux ; deux replays identiques 8,036/7,801 s. 25–27 signatures distinctes dédupliquées sur TRAIN/CAL seulement. Le calcul du nombre de têtes correctes utilise les réponses après coup ; il ne constitue jamais une variable de prédiction. Réserve fermée.

| Fenêtre | Cibles | Erreurs LAST | Réparables | Minorité correcte | Majorité correcte | Égalité | Bons LAST exposés | BA random attendue |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 204 | 200 | 181 | 19 | 0 | 159 | 46,655 |
| 2016 | 366 | 190 | 187 | 187 | 0 | 0 | 171 | 48,092 |
| 2017 | 365 | 164 | 164 | 108 | 41 | 15 | 201 | 51,091 |
| 2018 | 365 | 162 | 162 | 144 | 18 | 0 | 203 | 51,250 |
| 2019 | 365 | 186 | 185 | 113 | 72 | 0 | 179 | 49,762 |
| 2020–21 | 731 | 315 | 315 | 295 | 20 | 0 | 414 | 52,868 |

**2020–21 :** 315 erreurs de LAST, toutes réparables par au moins une des 27 signatures. Mais **295/315 (93,65 %) nécessitent de suivre une minorité**, dont 109/125 (87,2 %) en classe 0 et 186/190 (97,89 %) en classe 1. La majorité simple ne répare que 20 erreurs et ajoute 32 dommages. Même un oracle qui ne corrigerait que les cas où la majorité est juste, sans jamais endommager LAST, plafonnerait à 57,362 + 16/(2×333)×100 + 4/(2×398)×100 = **60,266 %** ; l'intégralité des corrections possibles est alors pratiquement nécessaire. Il ne faut pas confondre ce plafond avec le résultat réel du vote égal (56,173 %). À la fois 729/731 origines ont des têtes en désaccord et 414/416 bonnes prévisions de LAST sont exposées à une tête erronée. L'ensemble des désaccords est donc presque le support entier, pas un filtre discriminant.

| Sélecteur récent | Réparations (0/1) | Dommages (0/1) | Réparations minoritaires (0/1) | Réparables ignorées (0/1) |
|---|---:|---:|---:|---:|
| EQUAL | 16/4 | 3/29 | 0/0 | 109/186 |
| CAL-BEST | 47/29 | 18/67 | 33/25 | 78/161 |
| EWA-97 | 8/7 | 6/16 | 3/3 | 117/183 |
| EWA-995 | 2/3 | 3/6 | 1/2 | 123/187 |
| EWA-97-DELAY7 | 12/6 | 4/15 | 6/3 | 113/184 |
| EWA-995-DELAY7 | 4/3 | 2/7 | 3/2 | 121/187 |
| WIN-97 | 36/64 | 65/50 | 29/60 | 89/126 |
| WIN-97-DELAY7 | 33/55 | 71/51 | 27/51 | 92/135 |

Le meilleur EWA retardé récent capture 9 corrections minoritaires sur 295 ; WIN-97 en capture 89 mais endommage 115 décisions, contre 100 réparations toutes catégories. L'expert figé par CAL capture davantage de corrections rares que l'EWA, mais perd encore du côté de la classe 1. Le choix uniformément aléatoire d'une tête donnerait une BA attendue de 52,868 % (calcul analytique, pas simulation de hasard), environ 94,74 réparations pour 127,56 dommages. Les répartitions varient : 2019 n'a que 113/185 corrections minoritaires, 2016 toutes les 187. Cela interdit de généraliser la proportion 93,65 % en constante du marché.

**Implication pratique.** L'oracle toujours juste est quasiment disponible dans le menu, mais la majorité et les poids moyens écrasent les têtes dont l'avis est nécessaire sur les erreurs. Le test suivant doit mesurer la discrimination **avant la cible** entre (a) minorité qui répare LAST et (b) minorité qui casse une bonne décision, à support et classe contrôlés, sans utiliser ce diagnostic de réponses comme signal ni sélectionner sur le MONITOR. Ne pas augmenter arbitrairement le nombre de symboles, ni inverser systématiquement la majorité : les dommages potentiels sont presque aussi nombreux que les bonnes décisions. Aucun nouveau backtest, aucun résultat par origine publié.
