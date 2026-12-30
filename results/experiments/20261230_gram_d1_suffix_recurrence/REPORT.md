# Récurrence des suffixes de désaccords J1

**Non promu.** [Gel préalable](PREREGISTRATION.md) `cf3ea44cd46cb313b94ef5d5177b8c279c2fd31a`; [code](run.js) et [agrégats](metrics.json). Réserve 2022–2026 fermée.

Deux reprises exactes (35.158 s et 36.322 s) en V8 mono-isolat; FNV64 de la sortie JSON compacte `d875a20dbc39f5f3`. 288/288 BA parent reproduites, 36 nouveaux scores, 324 évaluations/rejeux. 6 561 mots synthétiques, 2 808 / 1 134 / 2 612 classes modifiées par la permutation conjointe préservant les trois derniers signes. 116 contrôles de préfixe. Données Bitstamp 2012–21 uniquement, FNV64 fixé; pas de publication de données par cas. Les témoins locaux LAST et COUNT8 ne sont pas les vecteurs exacts CUT/TWIN.

|Fenêtre|Bras|BA %|b LAST|b COUNT8|b permutation|R/D vs LAST|Support double|Cap double %|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|2015–2015|SUFFIX-PAIR|43.590|-4.322|-16.192|-9.290|36/40|352/365|56.992|
|2015–2015|SUFFIX-PAIR-PERM|48.891|1.718|-11.578|1.175|51/36|351/365|57.106|
|2015–2015|SUFFIX-TRIPLE|44.906|0.000|-16.406|0.000|3/0|359/365|55.393|
|2015–2015|SUFFIX-TRIPLE-PERM|44.640|-0.313|-16.516|-0.785|3/1|358/365|55.743|
|2015–2015|SUFFIX-OPP|47.181|-1.401|-12.963|-8.530|77/67|364/365|56.625|
|2015–2015|SUFFIX-OPP-PERM|49.429|-0.397|-10.800|-4.050|75/54|364/365|56.789|
|2016–2016|SUFFIX-PAIR|48.407|-1.280|-11.114|-1.167|50/58|336/366|53.919|
|2016–2016|SUFFIX-PAIR-PERM|44.963|-6.893|-14.097|-8.679|47/66|339/366|54.863|
|2016–2016|SUFFIX-TRIPLE|46.932|0.000|-13.006|0.000|0/0|356/366|53.810|
|2016–2016|SUFFIX-TRIPLE-PERM|46.932|0.000|-13.006|0.000|0/0|356/366|53.132|
|2016–2016|SUFFIX-OPP|48.636|-2.531|-11.223|-3.657|42/39|362/366|55.284|
|2016–2016|SUFFIX-OPP-PERM|48.104|-1.348|-11.399|-4.689|20/22|364/366|54.148|
|2017–2017|SUFFIX-PAIR|47.683|-9.917|-6.319|-6.741|76/126|341/365|56.319|
|2017–2017|SUFFIX-PAIR-PERM|51.037|-6.685|-4.078|-0.111|77/91|360/365|58.010|
|2017–2017|SUFFIX-TRIPLE|47.304|-11.648|-6.920|-7.148|141/174|363/365|54.339|
|2017–2017|SUFFIX-TRIPLE-PERM|50.800|-6.159|-3.247|-0.519|68/111|362/365|53.403|
|2017–2017|SUFFIX-OPP|51.471|-6.372|-2.855|-3.008|80/73|360/365|53.705|
|2017–2017|SUFFIX-OPP-PERM|50.442|-6.721|-4.091|-4.436|76/73|362/365|57.194|
|2018–2018|SUFFIX-PAIR|51.674|-8.361|-3.902|-4.369|59/72|356/365|56.354|
|2018–2018|SUFFIX-PAIR-PERM|51.954|-7.610|-2.981|-3.824|56/68|362/365|56.144|
|2018–2018|SUFFIX-TRIPLE|52.891|-4.722|-2.248|-5.751|14/24|364/365|55.632|
|2018–2018|SUFFIX-TRIPLE-PERM|55.352|-3.025|-0.138|-0.294|22/23|364/365|56.295|
|2018–2018|SUFFIX-OPP|53.849|-6.345|-1.484|-1.412|89/97|360/365|55.896|
|2018–2018|SUFFIX-OPP-PERM|52.591|-6.593|-2.141|-4.106|51/62|362/365|55.632|
|2019–2019|SUFFIX-PAIR|47.346|-8.651|-6.525|-1.803|113/121|351/365|53.931|
|2019–2019|SUFFIX-PAIR-PERM|45.202|-9.367|-9.294|-7.127|45/61|351/365|56.174|
|2019–2019|SUFFIX-TRIPLE|49.135|-3.874|-6.064|-3.597|79/74|361/365|52.757|
|2019–2019|SUFFIX-TRIPLE-PERM|49.785|-3.357|-4.184|-2.579|80/82|361/365|51.979|
|2019–2019|SUFFIX-OPP|43.597|-11.970|-11.042|-7.841|73/90|361/365|57.119|
|2019–2019|SUFFIX-OPP-PERM|47.447|-8.728|-7.413|-0.309|102/109|362/365|54.974|
|2020–2021|SUFFIX-PAIR|52.689|-8.472|-3.258|-6.800|110/155|688/731|57.362|
|2020–2021|SUFFIX-PAIR-PERM|55.468|-4.401|-0.870|-1.042|82/100|681/731|57.362|
|2020–2021|SUFFIX-TRIPLE|55.974|-2.816|-0.228|-1.151|26/31|714/731|57.362|
|2020–2021|SUFFIX-TRIPLE-PERM|55.312|-4.263|-0.925|-2.396|52/65|717/731|57.362|
|2020–2021|SUFFIX-OPP|52.486|-9.412|-4.034|-3.851|188/203|727/731|57.362|
|2020–2021|SUFFIX-OPP-PERM|53.155|-7.295|-3.530|-2.475|123/160|725/731|57.362|

### Lecture

- 2020–21 SUFFIX-TRIPLE : **55,974 %** contre LAST 57,362 %, COUNT8 52,992 %. 57 décisions modifiées : 26 réparations classe 1 et 31 dégradations classe 0. Bornes des gains −2,816 / −0,228 / −1,151 pp contre LAST / COUNT8 / permutation. Support double 714/731; plafond supporté exactement LAST. Aucun gain robuste.
- SUFFIX-PAIR et SUFFIX-OPP donnent 52,689 et 52,486 %, sous leurs permutations appariées. Tous six plafonds récents exactement LAST, même si les tokens réagissent aux permutations. Le modèle conditionnel local ne récupère pas le bénéfice espéré d'un retour du suffixe.
- Maximum 55.974 % (SUFFIX-TRIPLE, 2020); maximum plafond supporté 58.010 % (SUFFIX-PAIR-PERM, 2017, réel 51.037 %). Une seule borne positive vs LAST sur 36 (permutation 2015), zéro vs COUNT8, zéro vs les deux, zéro BA ou cap double ≥60 %, deux copies exactes de LAST. Le témoin à permutation partielle n'est pas un modèle à information future ; il conserve histogramme et suffixe et détruit seulement une partie de l'ordre. Conclusion limitée à cette syntaxe et ces fenêtres, pas à l'ensemble des séquences ni à la rentabilité.
