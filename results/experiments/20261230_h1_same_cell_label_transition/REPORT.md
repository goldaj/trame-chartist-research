# Transitions de labels H+1 dans une même cellule

Transport direct de l'expérience J+1 négative, protocole 61973d086da0a6a1d1bc4d406fcf67db16933ca2. **Résultat négatif.** 166/166 BA parent identiques, 16 scores (4 témoins CELL, 12 transitions), 16 SHA, 60106 fixtures héritées, 364 préfixes des caractéristiques, 256 fixtures de mémoire (128 par fenêtre), 20 préfixes décisionnels. Deux sorties octet pour octet identiques (11,093 et 10,878 s), SHA256 eacd180ccc97d2c5b3291a85268eec0db08febc5ffb5c0a1e00fee7d5b8a6429 pour la sortie locale complète. Réserve fermée.

| MONITOR | Partition | Règle | BA % | Support / 1335 | R/D vs LAST | Borne vs LAST (pp) | vs COUNT | vs CELL | Changements vs CELL |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | COUNT | CELL | 54.648 | 1301 | 101/103 | -2.000 | -2.304 | 0.000 | 0 |
| 2019AugSep | COUNT | LAST-RETURN | 53.946 | 1257 | 106/119 | -2.777 | -3.101 | -1.839 | 85 |
| 2019AugSep | COUNT | PAIR-RETURN | 54.388 | 1198 | 116/125 | -2.534 | -2.828 | -1.572 | 121 |
| 2019AugSep | COUNT | SEVENTH-RETURN | 56.182 | 1252 | 116/102 | -0.739 | -1.031 | 0.180 | 110 |
| 2019AugSep | COMPACT | CELL | 56.753 | 971 | 145/125 | -0.258 | -0.586 | 0.000 | 0 |
| 2019AugSep | COMPACT | LAST-RETURN | 55.719 | 725 | 182/172 | -1.799 | -2.025 | -2.691 | 162 |
| 2019AugSep | COMPACT | PAIR-RETURN | 55.824 | 348 | 170/162 | -1.521 | -1.786 | -2.157 | 76 |
| 2019AugSep | COMPACT | SEVENTH-RETURN | 54.480 | 656 | 150/159 | -2.589 | -2.866 | -3.991 | 183 |
| 2019NovDec | COUNT | CELL | 56.076 | 1315 | 103/115 | -2.699 | -2.709 | 0.000 | 0 |
| 2019NovDec | COUNT | LAST-RETURN | 56.252 | 1278 | 114/124 | -2.620 | -2.622 | -0.972 | 90 |
| 2019NovDec | COUNT | PAIR-RETURN | 57.134 | 1212 | 139/138 | -1.841 | -1.812 | -0.341 | 117 |
| 2019NovDec | COUNT | SEVENTH-RETURN | 56.477 | 1272 | 101/109 | -2.374 | -2.302 | -0.780 | 100 |
| 2019NovDec | COMPACT | CELL | 53.994 | 1027 | 116/158 | -5.137 | -5.159 | 0.000 | 0 |
| 2019NovDec | COMPACT | LAST-RETURN | 52.809 | 801 | 162/219 | -6.702 | -6.679 | -2.616 | 157 |
| 2019NovDec | COMPACT | PAIR-RETURN | 53.894 | 389 | 156/199 | -5.685 | -5.669 | -1.443 | 109 |
| 2019NovDec | COMPACT | SEVENTH-RETURN | 54.003 | 729 | 145/186 | -5.252 | -5.257 | -1.633 | 203 |

COUNT PAIR-RETURN atteint 57,134% en novembre–décembre contre CELL 56,076%, avec 117 changements (65 réparations,52 dégâts), mais borne −0,341 point vs CELL et −1,841 vs LAST. En août–septembre, 54,388%, borne −1,572 vs CELL. Le témoin ancien SEVENTH-RETURN en août–septembre bat CELL (+0,180 point borne) mais ni LAST ni COUNT, et ne transporte pas. COMPACT dernier label réduit CELL dans les deux fenêtres ; les paires n'ont que 348/389 origines supportées, contre 971/1027 pour CELL. Aucun des 16 scores ne franchit 60% ni ne possède une borne positive LAST. Cela ne démontre pas l'absence de signal dans toutes les mémoires possibles : uniquement absence de gain confirmé pour cette mémoire fixe, avec ces supports. Ne pas retuner les retards ou la longueur après ce résultat.
