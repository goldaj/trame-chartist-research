# GRAM · Les barrières neutres expliquent une partie du contraste de permutation

Protocole [gelé](PROTOCOL.md) avant calcul (`5319274b874bd2f7de66f4d79d6bffea5061d7e2`). 48/48 BA du parent exactement reproduites, 18 nouveaux témoins conditionnels, 66 évaluations/rejeux, **aucun nouvel alphabet**. 6 561 mots synthétiques, 4 050 transformations non identiques, 684 / 326 / 556 distinctions de code ; positions neutres, histogrammes des deux indicatrices et dernier demi-mot conservés exactement. 116 contrôles de préfixe. Deux exécutions identiques 4.075/4.216 s, FNV agrégats `4ebb333e854b80f5`. Pas de données 2022–26.

| Fenêtre | Code | BA réelle | ancien témoin | témoin conditionnel | borne vs ancien | borne vs conditionnel | borne vs LAST | borne vs COUNT |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | BARRIER-EXCESS | 48,397 | 44,009 | 46,818 | -1,534 | -0,083 | -1,506 | -13,306 |
| 2015 | BARRIER-LAST | 45,540 | 45,321 | 44,939 | -2,252 | -2,230 | -1,509 | -15,068 |
| 2015 | BARRIER-SURVIVORS | 51,303 | 47,046 | 51,618 | -0,978 | -2,549 | 0,331 | -8,694 |
| 2016 | BARRIER-EXCESS | 48,608 | 45,577 | 49,652 | 0,000 | -2,153 | -1,554 | -11,577 |
| 2016 | BARRIER-LAST | 48,516 | 49,240 | 47,885 | -2,399 | 0,000 | -0,070 | -10,707 |
| 2016 | BARRIER-SURVIVORS | 47,930 | 50,705 | 49,139 | -9,901 | -2,976 | -4,055 | -11,202 |
| 2017 | BARRIER-EXCESS | 46,260 | 50,227 | 52,728 | -11,118 | -12,892 | -11,591 | -8,770 |
| 2017 | BARRIER-LAST | 51,417 | 48,902 | 49,486 | -1,303 | -2,013 | -4,648 | -3,486 |
| 2017 | BARRIER-SURVIVORS | 47,195 | 43,972 | 49,007 | -3,240 | -4,033 | -12,344 | -8,462 |
| 2018 | BARRIER-EXCESS | 55,330 | 51,084 | 52,685 | 0,188 | -1,483 | -4,332 | -0,534 |
| 2018 | BARRIER-LAST | 45,187 | 44,886 | 50,667 | -1,368 | -8,870 | -15,378 | -9,973 |
| 2018 | BARRIER-SURVIVORS | 49,245 | 51,526 | 49,814 | -6,659 | -2,083 | -11,095 | -6,417 |
| 2019 | BARRIER-EXCESS | 44,510 | 44,011 | 43,479 | -3,556 | -1,922 | -10,768 | -11,267 |
| 2019 | BARRIER-LAST | 47,926 | 49,139 | 48,275 | -2,779 | -1,232 | -5,754 | -5,639 |
| 2019 | BARRIER-SURVIVORS | 46,966 | 46,849 | 46,434 | -5,917 | -1,665 | -9,895 | -7,469 |
| 2020–21 | BARRIER-EXCESS | 49,603 | 52,440 | 47,142 | -5,720 | 0,988 | -11,533 | -6,557 |
| 2020–21 | BARRIER-LAST | 55,345 | 50,704 | 54,889 | 2,189 | -0,412 | -5,749 | -0,551 |
| 2020–21 | BARRIER-SURVIVORS | 53,973 | 48,528 | 54,099 | 1,821 | -1,126 | -6,543 | -2,449 |

BA en %, bornes en points. LAST récent 57,362 %, COUNT8 52,992 %. EXCESS2018 : ancien contrôle battu dans le parent, mais borne conditionnelle −1,483 ; récent 49,603 vs 47,142, borne +0,988 (47 réparations / 28 nuisances : 16/13 et 31/15 par classe), sans battre LAST. LAST récent : 55,345 vs ancien50,704 puis conditionnel54,889, borne +2,189→−0,412, seulement 19 décisions différentes (12 réparations classe1, 7 nuisances classe0). SURVIVORS : 53,973 vs ancien48,528 puis conditionnel54,099, borne +1,821→−1,126. Le contrôle conditionnel ne conserve pas tous les autocorrélats, il ne démontre pas une causalité ni une absence générale de signal.

**4/18 bornes positives contre ancien témoin, 1/18 contre conditionnel, 0 conjointes contre LAST/COUNT, aucun 60 %.** Tous les plafonds double-support récents coïncident avec LAST. Maximum global 57,641 %. Les résultats ne justifient aucune promotion. Le contrôle plus proche de la structure rend deux contrastes récents nettement moins convaincants ; l'ordre de signe seul n'est pas isolé par la permutation libre. Conserver cette exigence de support avant futurs fits.

[Code](run.js) · [Données agrégées](metrics.json). Réserve fermée ; pas de prévision publique par cas.
