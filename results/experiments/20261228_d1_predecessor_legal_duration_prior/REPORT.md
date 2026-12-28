# Validation J+1 du prior admissible durée–désaccord

Préenregistrement `0e4a361617e3d68eab34ab92613eeb543b2567be`, 26 244 fixtures, 209 952 vérifications préfixes, 42 cellules admissibles sur144 ; toutes clés TRAIN et DEV vérifiées. 38 cellules observées TRAIN pour chaque parseur et les six fenêtres, 12/12 BA anciennes reproduites, 42 évaluations. 

| DEV | LAST | C NOMINAL | C LEGAL | C EQUALCELL | P NOMINAL | P LEGAL | P EQUALCELL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 48.562 | 48.562 | 48.562 | 44.489 | 44.489 | 44.489 |
| 2016 | 53.068 | 45.870 | 45.870 | 45.870 | 52.308 | 52.308 | 52.308 |
| 2017 | 46.597 | 51.516 | 51.516 | 51.516 | 45.907 | 45.907 | 45.907 |
| 2018 | 55.632 | 48.401 | 48.401 | 48.401 | 51.257 | 51.257 | 51.257 |
| 2019 | 51.005 | 49.758 | 49.758 | 49.758 | 53.582 | 53.582 | 53.582 |
| 2020–21 | 57.362 | 50.372 | 50.372 | 50.372 | 55.281 | 55.281 | 55.281 |

**Aucun changement de décision** par correction du prior dans toutes fenêtres, malgré déplacement maximal de la probabilité jusqu'à 4,728 pp (C 2015) /1,820 pp (P2015). LEGAL améliore légèrement NLL vs nominal dans 12/12 comparaisons, mais en 2020/21 P-LEGAL NLL0,690181 (nominal0,690219 et LAST0,690980) sans gain directionnel ; C-LEGAL 0,701095. EQUALCELL préserve presque les valeurs. Les décisions du décodeur ne dépendent pas de ce choix de masse dans ces cohortes ; correction souhaitable pour représenter l'alphabet, pas un moyen de franchir 60 %. 38 états occupés ne démontre pas que les 4 restants sont irréalisables. Aucun nouveau fit sur réserve ni retune. Données Bitstamp préexistantes, code et agrégats seulement. Rejouer `node run.js prefix.csv`, lignes1–3654.