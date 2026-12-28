# H+1 — rayon exact des tables de marques

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/4a4d0ffc5b2349aad362f598dcb03af006f26128/research/glass_ceiling/20261228_h1_mark_context_contamination_radius/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json)

9 680 états de comptes confrontés à l'énumération exhaustive ; 2 500 fixtures d'invariance des marques dont 840 START/ARRIVE distinctes. Les douze SHA des archives 2018 correspondent. 8 740 cibles TRAIN, 4 393 classes 0, 4 347 classes 1. Aucune archive DEV 2019 lue. Formule et preuve du rayon identiques à [J+1](../20261228_d1_mark_context_contamination_radius/REPORT.md). Deux exécutions réussies ; la première sortie affichée était tronquée, la seconde compacte est conservée.

| Bras | Rayon minimal | Masse TRAIN rayon ≤5 | Masse divergente de LAST | Masse divergente rayon ≤5 |
|---|---:|---:|---:|---:|
| LAST | 542 | 0 | 0 | 0 |
| START | 41 | 0 | 754 | 0 |
| ARRIVE | 62 | 0 | 0 | 0 |
| JOINT | 2 | 771 | 1525 | 771 |
| COUNT | 4 | 1458 | 1047 | 771 |
| LAG-JOINT | 6 | 0 | 0 | 0 |
| LAG-COUNT | 23 | 0 | 0 | 0 |
| RICH | 2 | 489 | 457 | 60 |
| RICH-COUNT | 1 | 1003 | 1059 | 352 |
| RICH-LAG-COUNT | 1 | 1194 | 962 | 622 |
| BODY | 5 | 131 | 146 | 0 |

LAST est particulièrement stable : rayon minimal 542 sur l'année pleine, 111/155/125/146 sur les quatre trimestres séparés. Aucune cellule LAST à rayon ≤10. Cependant cette stabilité n'établit aucune nouvelle amélioration hors échantillon.

JOINT a 771/1 525 observations divergentes dans des cellules de rayon ≤5 (50,56 %) ; COUNT 771/1 047 (73,64 %). Toutes les divergences utiles potentielles ne sont pas fragiles : START diverge sur 754 observations avec rayon >5, et RICH sur 457 dont seulement 60 à rayon ≤5. Pourtant le pilote H+1 ne démontrait pas de transport. Les témoins ARRIVE, LAG-JOINT et LAG-COUNT reproduisent exactement la décision LAST sur toute la masse TRAIN occupée ; des cellules non occupées ne sont pas certifiées par cette égalité. Les trimestres réduisent le support et accentuent généralement la fragilité des contextes enrichis : Q4, COUNT a 181/181 divergences à rayon ≤5, contre 0/65 au Q2.

Conclusion : le rayon permet de mesurer la marge statistique d'une cellule indépendamment de l'occupation nominale et de distinguer de vrais désaccords stables de petits écarts de comptes. Il ne garantit pas la transférabilité. Ne pas transformer ces observations en seuil choisi après score ; aucun fit marché supplémentaire et aucun 60 % confirmé.

Rejouer avec les trois répertoires natifs H1 2018 : `python run.py Q1Q2 Q3 Q4`. Aucun prix ni prévision individuelle publié.
