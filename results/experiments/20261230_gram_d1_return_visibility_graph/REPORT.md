# GRAM D1 · Visibilité horizontale dans les rendements

**Résultat négatif.** La topologie des amplitudes signées n'apporte pas de gain robuste, même si elle distingue de nombreux mots du simple rang du dernier élément. Ceci teste le graphe des rendements, pas la réoptimisation du graphe des clôtures.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](results.json) · [Parent](../20261230_gram_d1_two_read_adaptive_budget/REPORT.md). Préenregistrement `44add899852ad69617955c3e564bba1673576e87`, code vérifié avant calcul. 12/12 BA LAST/COUNT exactes, 6 561 mots synthétiques, 2 247 distinctions signé/absolu et 3 016 signé/inversé. 116 préfixes ; deux exécutions V8 indépendantes identiques (10324/10239 ms, FNV64 `d7ba5ee160bfb0eb`). 60 scores nouveaux dont témoins, 72 évaluations/rejeux.

| Bras 2020–21 | BA % | Borne gain LAST (pt) | Borne gain COUNT (pt) | Double soutien /731 | Plafond double soutien % |
|---|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — |
| VIS-SIGNED | 55,783 | -4,062 | -0,883 | 721 | 57,362 |
| VIS-ABS | 51,766 | -8,451 | -4,580 | 717 | 57,362 |
| VIS-SIGN | 52,881 | -7,059 | -3,380 | 731 | 57,362 |
| VIS-SIGNED-REV | 53,822 | -7,180 | -2,782 | 714 | 57,828 |
| VIS-SIGNED-ROT | 54,460 | -5,428 | -1,779 | 684 | 57,362 |
| VIS-SIGNED-LAG7 | 51,592 | -10,311 | -4,978 | 731 | 57,362 |
| VIS-ABS-REV | 51,546 | -9,214 | -4,425 | 686 | 57,362 |
| TOTAL-SIGNED | 48,647 | -13,375 | -8,656 | 730 | 57,362 |
| TOTAL-ABS | 47,572 | -14,276 | -8,510 | 677 | 57,362 |
| RANK-LAST | 53,707 | -6,553 | -2,514 | 726 | 57,681 |

- VIS-SIGNED 55,783 %, 104 réparations et 99 dommages vs LAST, principalement répartis entre classes opposées (classe0 6R/96D, classe1 98R/3D), borne −4,062 pt LAST. Le code se distingue du rang du dernier rendement sur 448/731 dates ; borne vs rang −0,893 pt. Il dépasse nominalement VIS-ABS et VIS-SIGN, avec bornes +0,994/+1,137, mais pas les références, ni l'ordre inversé/roté à borne positive. 
- Les contrôles de contenu changent davantage de codes : REV 450/731, ROT 550/731. Les deux bornes positives LAST de 2019 concernent REV et ROT, pas le graphe signé causal à l'ordre initial, et sont négatives contre COUNT.
- Meilleure BA toutes fenêtres : VIS-ABS-REV 56,016 % en 2018, borne −3,023 LAST ; 6/60 bornes positives LAST, 1/60 COUNT, aucune simultanément. Plafond maximal 58,900 % (VIS-SIGNED-ROT 2018), récent 57,828 % (REV). Le graphe total des arêtes dégrade les résultats récents ; les ordres globaux d'arêtes sont des invariants de l'inversion, pas des preuves d'ordre causal. 0/60 scores ≥60 %.

Aucun modèle promu. Réserve fermée. Ne pas retuner les catégories.
