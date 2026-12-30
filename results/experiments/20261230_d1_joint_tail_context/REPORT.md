# Cellules conjointes de contexte des mèches J1

**Non promu.** [Gel préalable](PREREGISTRATION.md) `29a96cffdf3a4a72af0a5d726e5e1a4b0d43be80`; [code](run.js), [agrégats](metrics.json). Réserve fermée.

360/360 BA parent reproduites exactement, 36 scores nouveaux/396 évaluations et rejeux. Préfixe BTC 2012–2021 FNV `8bc16902c74ab2e0`, 6 561 mots synthétiques, distinctions des codes 4 732/4 122/4 122 (pour les deux derniers, contraste synthétique générique, non décompte observé de la réutilisation). Décodage exact des 50 cellules, 116 préfixes. Deux calculs identiques 37.808 et 38.308 s, FNV sortie `85db322b9827b77f`. Aucun résultat individuel.

|Fenêtre|Bras|BA %|b LAST|b COUNT8|b rotation|R/D vs LAST|Support double|Cap double %|
|---|---|---:|---:|---:|---:|---:|---:|---:|
|2015–2015|JOINT-LEADS|46.053|-1.419|-15.138|-8.959|42/35|139/365|49.162|
|2015–2015|JOINT-LEADS-ROT|51.204|3.567|-10.337|1.350|63/38|178/365|52.170|
|2015–2015|JOINT-TAIL-REUSE|45.189|-2.182|-15.690|-3.596|31/27|50/365|44.890|
|2015–2015|JOINT-TAIL-REUSE-ROT|45.255|-2.328|-15.194|-3.526|49/45|128/365|50.890|
|2015–2015|JOINT-NET-GAP|43.210|-3.481|-18.989|-2.198|22/26|76/365|48.231|
|2015–2015|JOINT-NET-GAP-ROT|43.276|-3.122|-17.972|-2.205|17/21|40/365|45.522|
|2016–2016|JOINT-LEADS|48.645|-2.360|-12.120|-8.000|55/53|214/366|53.526|
|2016–2016|JOINT-LEADS-ROT|51.960|1.057|-8.602|-1.940|70/52|175/366|56.227|
|2016–2016|JOINT-TAIL-REUSE|49.240|-1.616|-9.891|-5.380|69/60|170/366|53.471|
|2016–2016|JOINT-TAIL-REUSE-ROT|50.375|-1.432|-9.163|-3.496|68/48|124/366|49.432|
|2016–2016|JOINT-NET-GAP|44.112|-6.446|-15.683|-5.776|38/45|60/366|50.540|
|2016–2016|JOINT-NET-GAP-ROT|47.518|-2.862|-12.312|0.744|43/35|130/366|52.308|
|2017–2017|JOINT-LEADS|51.560|-5.621|-4.313|-2.401|79/87|149/365|58.809|
|2017–2017|JOINT-LEADS-ROT|50.314|-7.417|-4.621|-5.113|72/91|230/365|57.703|
|2017–2017|JOINT-TAIL-REUSE|48.857|-8.335|-5.450|-6.842|50/66|169/365|55.108|
|2017–2017|JOINT-TAIL-REUSE-ROT|52.360|-5.617|-3.719|0.219|61/59|175/365|55.614|
|2017–2017|JOINT-NET-GAP|50.392|-8.309|-5.450|-5.768|58/72|75/365|53.419|
|2017–2017|JOINT-NET-GAP-ROT|50.483|-8.996|-5.486|-5.714|80/102|90/365|54.216|
|2018–2018|JOINT-LEADS|54.466|-6.499|-1.569|-8.015|90/95|163/365|56.201|
|2018–2018|JOINT-LEADS-ROT|57.471|-3.297|1.018|-1.943|83/76|214/365|58.034|
|2018–2018|JOINT-TAIL-REUSE|51.631|-8.997|-3.907|-3.143|75/90|69/365|56.791|
|2018–2018|JOINT-TAIL-REUSE-ROT|49.613|-11.830|-6.744|-7.027|94/116|77/365|55.995|
|2018–2018|JOINT-NET-GAP|48.521|-11.538|-6.277|-11.539|58/85|81/365|57.018|
|2018–2018|JOINT-NET-GAP-ROT|54.151|-8.191|-2.958|0.053|90/95|83/365|55.737|
|2019–2019|JOINT-LEADS|47.848|-6.282|-7.954|-8.165|69/73|151/365|49.178|
|2019–2019|JOINT-LEADS-ROT|50.705|-2.214|-4.986|-2.474|85/80|188/365|54.530|
|2019–2019|JOINT-TAIL-REUSE|54.479|0.002|0.208|-2.232|97/77|88/365|53.648|
|2019–2019|JOINT-TAIL-REUSE-ROT|51.638|-3.292|-3.224|-7.074|83/73|89/365|50.624|
|2019–2019|JOINT-NET-GAP|50.358|-5.668|-4.479|-6.260|100/95|63/365|51.372|
|2019–2019|JOINT-NET-GAP-ROT|50.140|-3.647|-5.759|-6.083|77/74|55/365|52.718|
|2020–2021|JOINT-LEADS|50.473|-10.736|-5.732|-4.732|134/182|342/731|58.465|
|2020–2021|JOINT-LEADS-ROT|52.116|-9.412|-3.990|-1.530|167/199|370/731|59.620|
|2020–2021|JOINT-TAIL-REUSE|49.391|-11.655|-6.546|2.161|142/191|264/731|59.819|
|2020–2021|JOINT-TAIL-REUSE-ROT|43.545|-17.888|-12.613|-9.210|148/241|236/731|58.971|
|2020–2021|JOINT-NET-GAP|48.325|-13.243|-8.267|-0.222|126/187|123/731|57.693|
|2020–2021|JOINT-NET-GAP-ROT|44.100|-17.479|-12.410|-8.654|120/216|82/731|59.265|

### Lecture

- La combinaison réintroduit une marge de discrimination mais réduit fortement le support CAL : pour les vrais bras en 2020–21, 342/264/123 sur731 contre731 pour les marges temporelles correspondantes. TRAIN couvre encore731/731 sur ces trois bras. Le cap double est une autre politique (repli hors support TRAIN+CAL) que le score effectivement joué (support TRAIN) : il peut être inférieur à ce score, ne pas les confondre.
- JOINT-TAIL-REUSE en 2019 donne 54,479 %, 97R77D, bornes +0,0015/+0,2083 pp vs LAST/COUNT, mais −2,232 rotation. Sur 2020–21 il retombe à 49,391 vs LAST57,362 COUNT52,992, 142R191D (cl0 40R114D/cl1 102R77D), b−11,655/−6,546 ; même s'il bat son placebo de +2,161 pp en borne, le cap double reste 59,819 avec seulement 264/731 supportés. Le gain ponctuel ne se transfère pas.
- JOINT-LEADS récent 50,473,134R182D ; NET-GAP48,325,126R187D. Max réel57,471 pour le placebo LEADS-ROT 2018 ; max cap double59,819. 3/36 bornes positives LAST,2 COUNT,1 cumul (2019 isolé),0 BA/cap double≥60,0 alias. La multiplication des cellules sans données nouvelles ne résout pas la rareté et la fragilité des bonnes corrections. Aucune sélection post hoc.
