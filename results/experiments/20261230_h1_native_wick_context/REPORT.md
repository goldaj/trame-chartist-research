# H+1 — rang historique et alignement des mèches natives

**Négatif ; aucune promotion.** [Préenregistrement](PREREG.md) · [Code](run.py) · [Agrégats](METRICS.json). 132 scores/rejeux, 116/116 BA parent, 16 scores supplémentaires. 16 archives SHA-256, 60 106 fixtures parent, 26 581 nouvelles, 364 préfixes des caractéristiques. Deux reprises identiques : 7,413 et 6,732 secondes, SHA-256 de la sortie complète `c5f13fe557e50e8c03073321a2f4495b0ada408f63d7b740bfedd487b3388569`. TRAIN4 215, CAL4 416, deux fenêtres de 1 335 heures. Réserve fermée.

| Fenêtre | Bras | BA % | Borne absolue % | b vs LAST | b vs COUNT | b vs BODY | b vs CLOSEPOS | b vs TOTAL | b vs LAG7 | b vs ROT | R/D 0 ; 1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 2019AugSep | WICK-SIGN | 55,025 | 52,887 | 0,000 | -0,581 | -0,720 | 0,000 | -0,383 | 0,000 | -1,584 | 1/0 ; 0/0 |
| 2019AugSep | WICK-RANK8 | 54,954 | 52,848 | 0,000 | -0,632 | -0,798 | 0,000 | -0,471 | 0,000 | -1,646 | 0/0 ; 0/0 |
| 2019AugSep | CLOSEPOS-RANK8 | 54,954 | 52,848 | 0,000 | -0,632 | -0,798 | 0,000 | -0,471 | 0,000 | -1,646 | 0/0 ; 0/0 |
| 2019AugSep | TOTAL-RANK8 | 54,271 | 52,023 | -1,824 | -2,155 | -2,110 | -1,824 | 0,000 | -1,824 | -2,856 | 0/59 ; 45/0 |
| 2019AugSep | ABS-RANK8 | 54,954 | 52,848 | 0,000 | -0,632 | -0,798 | 0,000 | -0,471 | 0,000 | -1,646 | 0/0 ; 0/0 |
| 2019AugSep | WICK-LAG7 | 54,954 | 52,848 | 0,000 | -0,632 | -0,798 | 0,000 | -0,471 | 0,000 | -1,646 | 0/0 ; 0/0 |
| 2019AugSep | WICK-ALIGN8 | 54,790 | 52,707 | -0,632 | -1,021 | -1,057 | -0,632 | -0,723 | -0,632 | -1,918 | 5/4 ; 1/4 |
| 2019AugSep | WICK-ALIGN-ROT | 55,849 | 53,788 | 0,215 | -0,127 | -0,222 | 0,215 | 0,314 | 0,215 | 0,000 | 30/1 ; 2/17 |
| 2019NovDec | WICK-SIGN | 57,019 | 54,691 | 0,000 | -0,157 | -0,708 | 0,000 | -1,469 | 0,000 | -0,485 | 0/0 ; 0/0 |
| 2019NovDec | WICK-RANK8 | 57,019 | 54,691 | 0,000 | -0,157 | -0,708 | 0,000 | -1,469 | 0,000 | -0,485 | 0/0 ; 0/0 |
| 2019NovDec | CLOSEPOS-RANK8 | 57,019 | 54,691 | 0,000 | -0,157 | -0,708 | 0,000 | -1,469 | 0,000 | -0,485 | 0/0 ; 0/0 |
| 2019NovDec | TOTAL-RANK8 | 57,559 | 55,389 | -0,404 | -0,365 | -0,741 | -0,404 | 0,000 | -0,404 | -0,247 | 0/32 ; 38/0 |
| 2019NovDec | ABS-RANK8 | 57,019 | 54,691 | 0,000 | -0,157 | -0,708 | 0,000 | -1,469 | 0,000 | -0,485 | 0/0 ; 0/0 |
| 2019NovDec | WICK-LAG7 | 57,019 | 54,691 | 0,000 | -0,157 | -0,708 | 0,000 | -1,469 | 0,000 | -0,485 | 0/0 ; 0/0 |
| 2019NovDec | WICK-ALIGN8 | 56,725 | 54,389 | -0,901 | -0,910 | -1,241 | -0,901 | -1,888 | -0,901 | -0,848 | 7/11 ; 5/5 |
| 2019NovDec | WICK-ALIGN-ROT | 56,650 | 54,493 | -1,241 | -1,238 | -1,518 | -1,241 | -2,144 | -1,241 | 0,000 | 26/1 ; 0/29 |

### Lecture

- WICK-RANK8, CLOSEPOS-RANK8, ABS-RANK8 et WICK-LAG7 sont **exactement LAST ajusté sur les 2 670 heures**, 54,954 puis57,019 %, aucune bascule. Pourtant les codes CLOSEPOS diffèrent du rang W sur 1 106/1 093 heures, ABS sur1 131/1 114, LAG sur1 217/1 207 ; la diversité des codes n'implique pas des décisions différentes. WICK-SIGN ne produit qu'une réparation dans la première fenêtre et aucune dans la seconde.
- TOTAL-RANK8 récent 57,559 %, 38 corrections toutes classe1, 32 dommages tous classe0, b−0,404 LAST, −0,365 COUNT, −0,741 BODY. Première fenêtre54,271 (45R classe1,59D classe0), non transporté. La fraction des mèches change donc le sens de certaines décisions, mais pas de manière robuste.
- WICK-ALIGN8 54,790 puis56,725 ; le témoin rotation fait55,849 puis56,650. La rotation change 861 codes sur 1 335 dans chacune des fenêtres. La seule borne positive contre LAST vient de la rotation en août–septembre (+0,215) et reste négative contre COUNT. Les comparaisons à soi sont zéro. Pas d'interprétation causale du meilleur témoin.
- 1/16 bornes positives LAST, 0/16 LAST+COUNT, 0/16 BA ou bornes absolues ≥60 %. Nombre de vecteurs distincts parmi huit bras : 5 dans le premier lot,4 dans le second. Le signe W est une composition de l'ouverture et de la clôture normalisées, pas une mesure indépendante. Aucun nouvel ajustement sur MONITOR ni extrapolation de rentabilité.

Le même obstacle de sélection et d'alias de décisions persiste à H+1. Aucun prix, poids ou résultat individuel publié. Réserve fermée.
