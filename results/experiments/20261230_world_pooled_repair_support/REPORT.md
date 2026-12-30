# WORLD J1 · Support mutualisé des corrections

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Préenregistrement `b08026a7498db71a42f151e6593d19f4645bbe2c`. 16 SHA,40/40 BA parent reproduites,160 nouvelles/200 évaluations-rejeux,256 fixtures du gate parent (pas des fixtures nouvelles du pooling),188 préfixes, deux reprises 8,089/7,904 s identiques (SHA-256 complet `9cd434932c364aa3fcfb0dce6738b311895ea3e90f87785a0b5246942f439df3`). 148 dates TRAIN communes, 444 lignes POOL et 148 MATCH, seuil inchangé.

| Actif / MONITOR | LAST | COUNT gate POOL | BODY gate POOL | VOL gate POOL | SPAN gate POOL | BODY MATCH | BODY gate SHIFT | SPAN gate SHIFT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 | 50,688 | 51,005 | 51,005 | 50,888 | 48,999 | 51,968 | 51,851 |
| BTC 2020–21 | 57,362 | 55,717 | 57,362 | 57,362 | 56,424 | 51,916 | 59,011 | 58,073 |
| ETH 2019 | 56,510 | 53,690 | 55,237 | 56,256 | 57,412 | 55,541 | 57,519 | 57,794 |
| ETH 2020–21 | 55,271 | 55,324 | 56,113 | 55,505 | 54,911 | 55,450 | 55,865 | 54,027 |
| XRP 2019 | 58,100 | 57,677 | 58,100 | 58,100 | 58,100 | 60,030 | 58,100 | 58,100 |
| XRP 2020–21 | 56,684 | 54,965 | 56,684 | 56,684 | 56,684 | 55,064 | 56,684 | 56,684 |
| LTC 2019 | 53,709 | 55,195 | 53,949 | 53,949 | 52,230 | 55,788 | 53,709 | 51,989 |
| LTC 2020–21 | 53,245 | 51,385 | 54,109 | 54,109 | 52,656 | 50,987 | 53,245 | 51,792 |

**Le support mutualisé ouvre des interventions, mais pas de gain.** 22/32 couples représentation-fenêtre POOL-GATE changent au moins une décision contre 0/32 MATCH-GATE et 22/32 SHIFT-GATE. Sur 24 couples de rangs BODY/VOL/SPAN, 14 deviennent actifs, contre zéro sous l'accord individuel du parent ; cette ouverture combine support & modèle et ne signifie pas 14 nouvelles sources indépendantes. BTC récent SPAN gate 56,424 % (13 réparations classe 0,23 dommages classe 1 ; borne −2,262 LAST et −2,749 SHIFT). BODY et VOL gates réels toujours identiques à LAST. Le témoin à labels décalés COUNT et BODY donne 59,011 % sur BTC récent (16R6D, borne +0,609 pp LAST mais −0,231 COUNT) et non un signal : ce sont précisément les seules deux bornes positives LAST des 160 nouveaux scores.

XRP 2019, BODY-MATCH sans gate : 60,030 % nominal (27R18D), borne absolue 56,376 %, borne de gain −0,489 LAST malgré +0,460 COUNT et +0,802 natif. En 2020–21, BODY-MATCH 55,064 % ; pas de validation de l'objectif. MATCH-GATE ne change aucune décision. Cette nouvelle source de score nominal près de 60 % exige du recul, ne pas la sélectionner selon MONITOR.

2/160 bornes positives LAST (deux témoins décalés), 0/160 LAST+COUNT, 1/160 BA nominales ≥60 %, 0/160 bornes absolues ≥60 %. Aucune promotion ni retuning. Les 3 marchés hors cible partagent les mêmes dates, leur pooling n'est pas une validation indépendante. Réserve fermée ; aucun prix ou décision individuelle publié, aucune transaction financière.
