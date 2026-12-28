# Factoriel : séparer horloge et lecture du mot précédent

Préenregistrement `0801ff9a5c5f1d1bc4da10aca92086fb7ba9042e`. 26 244 fixtures, 209 952 vérifications préfixes, 1 488 événements de frontière exactement partagés, 12/12 scores CC/PP reproduits des deux lots précédents. 42 évaluations. C signifie minimum sur phases cycliques, P phase0; premier caractère horloge, second contenu. Sur la même horloge, les segments et les mots précédents sont rigoureusement les mêmes. 

| DEV | LAST | C durée | P durée | CC | PP | CP | PC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 47.187 | 43.988 | 48.562 | 44.489 | 49.974 | 46.401 |
| 2016 | 53.068 | 48.022 | 54.753 | 45.870 | 52.308 | 51.658 | 51.703 |
| 2017 | 46.597 | 45.614 | 44.725 | 51.516 | 45.907 | 51.808 | 48.289 |
| 2018 | 55.632 | 53.781 | 50.814 | 48.401 | 51.257 | 50.820 | 50.967 |
| 2019 | 51.005 | 42.114 | 49.739 | 49.758 | 53.582 | 50.956 | 53.615 |
| 2020–21 | 57.362 | 51.117 | 52.753 | 50.372 | 55.281 | 48.803 | 52.018 |

2020/21 : à horloge C identique, 324/731 tokens diffèrent CC vs CP; à horloge P identique, 330/731 PP vs PC. CP 48,803 % vs CC 50,372, PC 52,018 vs PP 55,281. Utiliser phase cyclique seulement dans le contenu ne restaure donc pas l'avantage ; combinaison PP meilleure des quatre mais sous LAST 57,362. Les effets ne sont pas additifs : à C le contenu C est +1,569 pp, à P il est −3,263 pp. 2017 CP 51,808 % vs LAST 46,597, borne +1,103 pp et +38 corrections nettes, mais 2020/21 CP chute à 48,803. Ces fenêtres ont déjà été explorées, aucune indépendance. Le factoriel élimine le biais des durées et de référence précédente à horloge fixée, mais pas la dépendance temporelle ni la multiplicité. Aucun gain transporté, aucune promotion. CSV Bitstamp préexistant 2012–21, pas de réserve ni prix/poids par cas. 

Rejouer `node run.js prefix.csv` (lignes1–3654, empreinte vérifiée dans code).