# J+1 · Prior naturel et déplacement des seuils : déséquilibre, pas solution du plafond

[Protocole avant score](PROTOCOL.md) · [Code](run.js) · [Agrégats](METRICS.json). Préfixe Bitstamp 2012–21, support identique aux tests de rangs et mémoire locale ; 1 333 fixtures (1 297 du code parent et 36 contrôles de centrage), 116 contrôles de préfixe, reconstruction des log-odds testée pour chaque cas. Deux replays identiques. 17 bras ×6 fenêtres = 102 scores, pas d'oracle ni réglage sur TEST.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 |
| LAST+P | 50,000 | 50,000 | 50,000 | 50,000 | 50,000 | 50,000 |
| COUNT-EQUAL | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 |
| COUNT-NATURAL | 55,097 | 54,075 | 49,180 | 51,347 | 48,349 | 51,999 |
| COUNT-CENTER | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 |
| COUNT-CENTER-HALF | 55,274 | 52,234 | 49,180 | 51,347 | 50,239 | 52,992 |
| COUNT-OFFSET | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 |
| LAST-RANK-EQUAL | 50,754 | 51,218 | 50,023 | 57,698 | 49,758 | 53,299 |
| LAST-RANK-NATURAL | 52,655 | 48,608 | 53,821 | 58,803 | 50,313 | 52,412 |
| LAST-RANK-CENTER | 50,754 | 51,053 | 50,023 | 57,698 | 49,758 | 53,299 |
| LAST-RANK-CENTER-HALF | 51,668 | 49,130 | 50,023 | 57,782 | 50,140 | 53,633 |
| LAST-RANK-OFFSET | 44,059 | 46,932 | 50,000 | 55,632 | 48,995 | 57,362 |
| LAST-LOCAL-CENTER-EQUAL | 45,788 | 50,696 | 48,149 | 48,781 | 50,024 | 52,616 |
| LAST-LOCAL-CENTER-NATURAL | 46,439 | 50,760 | 49,491 | 51,629 | 47,588 | 50,273 |
| LAST-LOCAL-CENTER-CENTER | 45,788 | 50,696 | 48,149 | 48,781 | 49,808 | 52,616 |
| LAST-LOCAL-CENTER-CENTER-HALF | 45,722 | 52,189 | 48,149 | 49,629 | 49,608 | 52,714 |
| LAST-LOCAL-CENTER-OFFSET | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 |

**Prior naturel seul.** LAST+P reproduit la classe hausse constante sur les six fenêtres, BA 50 %. En 2020–21 le prior est +0,161 log-odds ; 398/731 bascules, rappels non-hausses/hausses 0/100 % contre LAST 62,462/52,261 %. 190 réparations et 208 dégradations, borne−10,466 pp. La BA mesure deux classes à poids égaux, donc un prior naturel inadapté au seuil .5 peut être nuisible sans modifier les tokens. Pour la mémoire locale, NATURAL change 326 décisions vs EQUAL ; 329 des 361 bascules vs LAST recouvrent celles de LAST+P (90,9 %). BA50,273 vs EQUAL52,616. Les deux autres NATURAL récents perdent également vs EQUAL.

**Centrage conditionnel.** Sur les 18 couples famille × fenêtre, seuls 11 changements de décision CENTER vs EQUAL (4 LAST-RANK 2016, 7 LAST-LOCAL 2019). En récent, tous les CENTER reproduisent EQUAL ; OFFSET tous reproduisent LAST. En 2017, OFFSET du rang seul change 148 décisions et reproduit le prior constant : la marge de base est sensible même à un faible décalage. Le demi-résidu du rang atteint 53,633 % récent vs53,299 EQUAL (17R12D, borne−0,907), toujours sous LAST57,362 (137R162D, borne−8,547). Le centrage LOCAL 2019 perd0,216 pp vs EQUAL, borne−0,995. Aucun CENTER ne bat EQUAL et LAST avec borne positive dans les deux fenêtres demandées.

La translation de seuil n'explique pas le plafond de ces trois grammaires déjà équilibrées ; leur contenu conditionnel n'améliore pas le prochain signe de façon robuste. Ne pas promouvoir, ni rechercher une nouvelle fraction de résidu sur ces TEST. Les scores des bras EQUAL répliquent les précédents et ne sont pas indépendants. Le centrage est une ablation et non une calibration probabiliste. Réserve 2022–26 fermée. Rejeu `node run.js PREFIXE_D1.csv` avec empreinte validée. Aucun prix ou résultat par origine publié.