# Phase UTC et rappel homophase H+1 — résultat
Protocole avant calcul : [PROTOCOL.md](PROTOCOL.md), version finale 52612e9ed29a8650a8ecd136529d72ef04fb5d28 (index lag corrigé avant toute exécution). 16 SHA déjà qualifiés vérifiés, 8 064 fixtures calendaires, 8 734 TRAIN 2018, deux fenêtres DEV 1 438 + 1 438. Grille continue, aucun état non vu. Aucun accès à la réserve 2022–26.

| Fenêtre | Bras | BA % | Borne unilatérale vs LAST (pp) | Réparations / dommages | NLL |
|---|---|---:|---:|---:|---:|
| 2019AugSep | LAST | 55,015 | 0,000 | 0/0 | 0.688567 |
| 2019AugSep | PHASE | 55,015 | 0,000 | 0/0 | 0.688152 |
| 2019AugSep | WEEKEND | 55,015 | 0,000 | 0/0 | 0.688921 |
| 2019AugSep | JOINT | 55,015 | 0,000 | 0/0 | 0.688649 |
| 2019AugSep | CALONLY | 51,747 | -6,340 | 338/388 | 0.693130 |
| 2019AugSep | COUNT8 | 55,015 | 0,000 | 0/0 | 0.688829 |
| 2019AugSep | JOINT-COUNT8 | 55,216 | -0,583 | 23/20 | 0.687483 |
| 2019AugSep | LAG24 | 55,015 | 0,000 | 0/0 | 0.689351 |
| 2019AugSep | LAG24-PHASE | 55,015 | 0,000 | 0/0 | 0.688374 |
| 2019NovDec | LAST | 56,893 | 0,000 | 0/0 | 0.683715 |
| 2019NovDec | PHASE | 56,893 | 0,000 | 0/0 | 0.684535 |
| 2019NovDec | WEEKEND | 56,893 | 0,000 | 0/0 | 0.683805 |
| 2019NovDec | JOINT | 56,893 | 0,000 | 0/0 | 0.684504 |
| 2019NovDec | CALONLY | 50,302 | -9,406 | 323/419 | 0.693360 |
| 2019NovDec | COUNT8 | 56,893 | 0,000 | 0/0 | 0.683296 |
| 2019NovDec | JOINT-COUNT8 | 56,605 | -0,783 | 9/13 | 0.685287 |
| 2019NovDec | LAG24 | 56,893 | 0,000 | 0/0 | 0.682560 |
| 2019NovDec | LAG24-PHASE | 56,893 | 0,000 | 0/0 | 0.683053 |

**Conclusion.** Six bras enrichis (PHASE, WEEKEND, JOINT, COUNT8, LAG24, LAG24-PHASE) reproduisent exactement les décisions LAST sur 2 876 origines, bien que leurs probabilités ne soient pas identiques. JOINT-COUNT8 change 43 cas au premier lot (23 réparations, 20 dommages ; +0,201 pp, borne −0,583) puis 22 cas au second (9/13 ; −0,289 pp, borne −0,783). La phase seule sans signe est inférieure à LAST sur les deux fenêtres. Le rappel à 24 h améliore descriptivement la NLL en nov.–déc. (0,682560 vs 0,683715) sans changement de décision. Aucun signal directionnel additionnel stable ; arrêter cette voie telle quelle, ne pas augmenter la granularité horaire a posteriori. CUT gelé 55,308 % reste descriptif, non apparié. Aucun 60 % confirmé ; 18 évaluations sur les mêmes deux fenêtres, pas 18 expériences indépendantes.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <2018H1/hourly> <2018Q3/hourly> <2018Q4/hourly> <archives2019>` ; fichiers natifs vérifiés par le code. [Code](run.py), [agrégats](metrics.json), sans prix ni sorties individuelles.
