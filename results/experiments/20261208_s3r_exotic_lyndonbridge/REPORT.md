# H1-673 LYNDONBRIDGE : les mèches ne gagnent pas à emprunter les frontières du corps

On prend une fenêtre terminée de seize heures. Le corps donne les frontières lexicales [de Duval](https://www.sciencedirect.com/science/article/pii/0196677483900172), les mèches donnent le contenu des facteurs. Les témoins utilisent les frontières propres aux mèches, décalent les longueurs du corps ou gardent le corps sur ses propres frontières. Les huit marges de base sont communes.

| Bras | Direction H+1 équilibrée | Brier |
|---|---:|---:|
| Mèches dans les frontières du corps | 55,613 % | 0,245558 |
| Mèches dans leurs propres frontières | 55,722 % | 0,245603 |
| Longueurs du corps tournées | 55,627 % | 0,245591 |
| Corps dans ses propres frontières | 55,609 % | 0,245552 |
| Marges seules | 55,687 % | 0,245603 |
| CUT intact | 55,714 % | 0,245642 |

Sur 43 056 fenêtres ajustables, les frontières propres aux mèches diffèrent dans 42 337 cas (98,3 %). La rotation change 40 553 coupes et 506 décisions. Face à CUT : −0,102 point, IC 95 % apparié [−0,239 ; +0,032] ; face au témoin à longueurs tournées : −0,014 point [−0,121 ; +0,093]. Le bras autonome des mèches est à +0,008 point brut du repère, pas le candidat préspécifié ni une percée. Le meilleur Brier vient du corps autonome ; pas de gain directionnel attribué au transfert de frontières.

[Protocole avant calcul](PROTOCOL.md), [métriques](metrics.json), [outil](../../../research/token_grammar/lyndonbridge_h1.py). Rejeu : `python research/token_grammar/lyndonbridge_h1.py exotic673/a` avec dépendances projet et BLAS mono-thread. Fixtures lexicales, marges et perturbation future, deux replays exacts. IC mensuels par 2 000 tirages et hachages dans les métriques. G1/G2/CX96 non rejoués dans ce test mécaniste. Aucun accès aux réserves ni marchés.
