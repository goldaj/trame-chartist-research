# Grammaire de la surprise préquentielle J+1

Protocole préalable [bf17437](https://github.com/goldaj/trame-chartist-research/commit/bf1743785adc79a3788577152c2416dd7ceb2bfa). 42 ajustements six fenêtres, première couche KT calculée avant chaque vraie réponse, actualisée seulement après observation, deuxième couche gelée avant TEST. Fixture préfixe invariant sous modification futur et probabilité KT manuelle : PASS. Deux calculs identiques. 

| Fenêtre | Bras | BA % | Borne basse Δ LAST pp | Changements | Comptes de bins |
|---|---|---:|---:|---:|---|
| 2015–2015 | LAST | 44.059 | 0.000 | 0 | — |
| 2015–2015 | Q0 | 44.059 | 0.000 | 0 | 0/365/0 |
| 2015–2015 | Q1 | 44.059 | 0.000 | 0 | 0/365/0 |
| 2015–2015 | Q4 | 44.059 | 0.000 | 0 | 17/342/6 |
| 2015–2015 | Q8 | 47.748 | -0.575 | 147 | 108/147/110 |
| 2015–2015 | DIFF | 46.167 | -0.227 | 56 | 132/104/129 |
| 2015–2015 | SUPPORT | 44.673 | -0.308 | 8 | 352/13/0 |
| 2016–2016 | LAST | 53.068 | 0.000 | 0 | — |
| 2016–2016 | Q0 | 53.068 | 0.000 | 0 | 0/366/0 |
| 2016–2016 | Q1 | 53.068 | 0.000 | 0 | 0/366/0 |
| 2016–2016 | Q4 | 50.760 | -4.076 | 13 | 9/353/4 |
| 2016–2016 | Q8 | 53.581 | -5.065 | 135 | 88/152/126 |
| 2016–2016 | DIFF | 50.513 | -8.700 | 191 | 119/90/157 |
| 2016–2016 | SUPPORT | 50.430 | -6.319 | 186 | 323/43/0 |
| 2017–2017 | LAST | 46.597 | 0.000 | 0 | — |
| 2017–2017 | Q0 | 46.597 | 0.000 | 0 | 0/365/0 |
| 2017–2017 | Q1 | 46.597 | 0.000 | 0 | 0/365/0 |
| 2017–2017 | Q4 | 46.306 | -1.861 | 16 | 14/335/16 |
| 2017–2017 | Q8 | 45.923 | -6.071 | 159 | 88/156/121 |
| 2017–2017 | DIFF | 46.153 | -5.837 | 162 | 125/91/149 |
| 2017–2017 | SUPPORT | 46.597 | 0.000 | 0 | 248/117/0 |
| 2018–2018 | LAST | 44.368 | 0.000 | 0 | — |
| 2018–2018 | Q0 | 44.368 | 0.000 | 0 | 0/365/0 |
| 2018–2018 | Q1 | 44.368 | 0.000 | 0 | 0/365/0 |
| 2018–2018 | Q4 | 49.399 | 1.873 | 175 | 10/344/11 |
| 2018–2018 | Q8 | 49.470 | 0.248 | 112 | 108/142/115 |
| 2018–2018 | DIFF | 50.056 | 0.530 | 111 | 131/96/138 |
| 2018–2018 | SUPPORT | 45.744 | -3.537 | 111 | 254/111/0 |
| 2019–2019 | LAST | 51.005 | 0.000 | 0 | — |
| 2019–2019 | Q0 | 51.005 | 0.000 | 0 | 0/365/0 |
| 2019–2019 | Q1 | 51.005 | 0.000 | 0 | 0/365/0 |
| 2019–2019 | Q4 | 51.636 | -0.244 | 10 | 10/345/10 |
| 2019–2019 | Q8 | 49.727 | -7.659 | 134 | 92/152/121 |
| 2019–2019 | DIFF | 48.331 | -9.057 | 143 | 126/84/155 |
| 2019–2019 | SUPPORT | 46.930 | -7.889 | 71 | 155/210/0 |
| 2020–2021 | LAST | 57.362 | 0.000 | 0 | — |
| 2020–2021 | Q0 | 57.362 | 0.000 | 0 | 0/731/0 |
| 2020–2021 | Q1 | 57.362 | 0.000 | 0 | 0/731/0 |
| 2020–2021 | Q4 | 56.688 | -2.133 | 38 | 14/693/24 |
| 2020–2021 | Q8 | 55.765 | -3.683 | 119 | 175/382/174 |
| 2020–2021 | DIFF | 53.406 | -7.485 | 245 | 278/208/245 |
| 2020–2021 | SUPPORT | 57.362 | 0.000 | 0 | 206/525/0 |

Q0 et Q1 ne sortent **jamais** du bin central [.4,.6) dans les six TEST : zéro changement de décision, exactement LAST. Le langage 8 signes produit des surprises diversement fortes (175/382/174 en 2020/21), mais Q8 fait55,765 % contre57,362 LAST, 119 bascules et borne−3,683 points. Q4 56,688 %, 38 bascules et borne−2,133 ; DIFF53,406 %. Le support du contexte8 n'atteint jamais 50 observations au moment de TEST de ces fenêtres. Le contexte long fournit de la diversité mais pas une correction directionnelle établie. En 2018 certains modèles battent le LAST mal orienté, ne se transportent pas. 

Le feedback de la vraie réponse est exploité exactement au moment où elle devient connue ; il ne suffit pas à améliorer le prochain signe avec cette représentation. Ne pas retuner les bornes ou la mémoire sur ces dates. TWIN non apparié, réserve fermée, aucune promotion. `node runner.js <CSV borné>` avec agrégats seulement.
