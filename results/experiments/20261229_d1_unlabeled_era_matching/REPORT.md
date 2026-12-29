# Sélecteur d'époque par proximité non étiquetée

**Résultat intéressant en 2019 mais pas de transport contre le témoin principal.** 60 évaluations, deux rejeux exacts, 256 fixtures de distances, 116 préfixes. Les années d'apprentissage sont fixes et leurs effectifs explicités ; 333 origines 2012, années suivantes 365/366. La distance ne lit aucun label TEST, même lorsque le contexte récent inclut une observation après l'embargo. Chaque prédiction garde la cible t+1, entraînement sur le bloc choisi avant l'origine, aucune réévaluation.

| Fenêtre | N | NearCount/Word choix différents | Changements count/far/word | LAST-FULL | COUNT8-FULL | LAST-RECENT | COUNT-RECENT | LAST-NEARCOUNT | COUNT-NEARCOUNT | LAST-FARCOUNT | COUNT-FARCOUNT | LAST-NEARWORD | COUNT-NEARWORD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 365 | 64 | 1/1/6 | 44,059 | 55,274 | 44,059 | 54,956 | 44,059 | 53,630 | 44,059 | 53,959 | 44,059 | 53,630 |
| 2016 | 366 | 134 | 16/4/15 | 46,932 | 54,954 | 53,068 | 54,579 | 45,907 | 51,145 | 52,967 | 55,806 | 44,487 | 52,106 |
| 2017 | 365 | 158 | 4/9/11 | 53,403 | 49,180 | 46,597 | 49,180 | 53,403 | 47,395 | 46,935 | 47,028 | 52,005 | 47,641 |
| 2018 | 365 | 119 | 18/13/26 | 55,632 | 51,347 | 55,632 | 52,975 | 54,008 | 51,358 | 45,227 | 47,896 | 55,632 | 52,744 |
| 2019 | 365 | 79 | 9/2/7 | 48,995 | 50,239 | 48,995 | 49,226 | 55,792 | 53,249 | 46,185 | 49,076 | 57,570 | 54,694 |
| 2020–21 | 731 | 436 | 51/10/29 | 57,362 | 52,992 | 57,362 | 53,654 | 52,453 | 51,953 | 51,123 | 50,486 | 56,286 | 55,410 |

**Lecture :** En 2019, LAST-NEARWORD atteint 57,570 % contre LAST-FULL48,995 %, 125 réparations/94 torts ; toutes les bornes positives (+2,468 vs LAST, +3,698 vs COUNT8-FULL, +2,468 vs LAST-RECENT, +4,192 vs LAST-FARCOUNT). LAST-NEARCOUNT 55,792 % : quatre bornes positives mais minimum +0,153. Les deux sélecteurs ne choisissent pas le même bloc sur 79/365 jours. Ce gain est sur un seul lot exploratoire, malgré le choix non étiqueté.

En 2020/21, la méthode près du mot atteint 56,286 %, contre LAST57,362 %, 57 réparations/64 torts (borne −2,988 pp), mais +0,0346 pp vs COUNT8-FULL et +0,356 pp vs LAST-FARCOUNT. COUNT-NEARWORD 55,410 % (borne +0,311 vs COUNT8-FULL et +1,602 vs COUNT-FARCOUNT, mais −5,135 vs LAST). Le sélecteur count change 51 fois, celui word 29 ; leurs choix divergent 436/731. Le voisin marginal ne transporte pas le sens des étiquettes. En 2016, le dernier bloc et même l'éloigné inversent des décisions de LAST ; la proximité ne résout pas la fragilité d'orientation.

La comparaison de proximité et éloignement est une comparaison de tailles proches, pas de durées parfaitement égales (année 2012 warmup). Les blocs sont choisis parmi des époques connues ; aucune garantie de stationnarité, aucune moyenne de profit et aucune multiplication des validations. Le taux de 60 % n'est pas établi ; TWIN56,317 % descriptif seulement, réserve fermée.
