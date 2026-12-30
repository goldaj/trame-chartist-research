# H1 · Transport de la grammaire à deux lectures d'amplitude

**Résultat négatif.** 18/20 objets sont exactement LAST dans les deux fenêtres H1 ; la seule tête modifiant des décisions est l'âge de la seconde lecture, et elle dégrade LAST. Le signal adaptatif ne se transporte pas.

[Protocole préalable](PROTOCOL.md) · [Code](run.py) · [Agrégats](results.json) · [Parent D1](../20261230_gram_d1_two_read_adaptive_budget/REPORT.md). Préenregistrement `1cbada04b9cfaec5de318fce8bce99946282645f`. 16/16 SHA-256 sources, 4/4 BA LAST/COUNT exactes, 6 561 mots synthétiques, 364 contrôles de préfixe. Deux exécutions mono-thread 2,985 et 2,905 s, fichiers identiques SHA-256 `44599bc452555770e4c461f454f6fc3160ab52d96a4218f8f4170f403a4bbc5b`. 24 scores/rejeux (20 nouveaux objets et 4 témoins).

| Bras | Août–sept. BA % | Nov.–déc. BA % | Double soutien A/B | Plafond double A/B % |
|---|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — |
| COUNT8 | 55,268 | 57,022 | — | — |
| OPP | 54,954 | 57,019 | 1335/1335 | 54,954 / 57,019 |
| SAME | 54,954 | 57,019 | 1335/1335 | 54,954 / 57,113 |
| EARLY | 54,954 | 57,019 | 1335/1335 | 54,954 / 57,019 |
| LATE | 54,954 | 57,019 | 1335/1335 | 55,381 / 57,019 |
| MID | 54,954 | 57,019 | 1335/1335 | 55,350 / 57,019 |
| OPP-SIGN | 54,954 | 57,019 | 1332/1334 | 54,954 / 57,019 |
| OPP-AGE | 54,759 | 56,464 | 1335/1335 | 55,411 / 57,103 |
| OPP-ROT | 54,954 | 57,019 | 1335/1335 | 55,322 / 57,019 |
| OPP-LAG7 | 54,954 | 57,019 | 1335/1335 | 54,978 / 57,019 |
| ALL8 | 54,954 | 57,019 | 1335/1335 | 55,095 / 57,473 |

- OPP, SAME et les trois lectures fixes donnent exactement LAST sur 2670 origines malgré 582/588 différences de code SAME vs OPP, 265/258 EARLY, 594/574 LATE. Soutien TRAIN/CAL complet sur les deux fenêtres pour toutes ces têtes. OPP-SIGN 1332/1334 soutenues, aucun changement. Même ALL8 hors budget = LAST.
- OPP-AGE émet 51/34 changements, 23R/28D puis 13R/21D ; toutes les réparations classe1, tous dommages classe0. Bornes −1,057/−1,191 pt contre LAST ; −1,395/−1,204 contre COUNT. Aucun gain transporté du D1.
- Plafond double soutien le plus haut 55,411 % (AGE août–sept.) puis 57,473 % (ALL8 nov.–déc., hors budget). OPP plafond LAST dans les deux. 0/20 BA ≥60 %, 0/20 bornes positives LAST/COUNT. Les codes supplémentaires et leur couverture ne fournissent donc pas une discrimination utile dans les cellules retenues.

Aucune promotion, aucun nouveau réglage, réserve fermée. Les lectures adaptatives constituent une contrainte abstraite d'information, pas une mesure de coût réel ou une stratégie financière.
