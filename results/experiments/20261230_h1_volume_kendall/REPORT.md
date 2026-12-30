# Concordance ordinale prix-volume · H+1

**Résultat négatif, non promu.** 30 décembre 2026 ; protocole gelé [avant calcul](https://github.com/goldaj/trame-chartist-research/commit/550cd50ced8f57128add0de7f9317a243415a4f9). 16 scores nouveaux + 4 rejeux des témoins, 4/4 BA parent exactes. Seize fichiers vérifiés par SHA-256, 4 215 TRAIN / 4 416 CAL, deux fenêtres 1 335 origines. Réserve 2022–2026 fermée. Exactitude équilibrée en %, bornes appariées à 95 % unilatérales en points, R/D réparations/dégâts vs LAST ajusté (pas LAST brut).

| Fenêtre | Candidat | BA | Borne vs LAST | Borne vs COUNT8 | Plafond dual | R/D |
|---|---|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,954 | — | — | — | — |
| 2019AugSep | COUNT8 | 55,268 | — | — | — | — |
| 2019AugSep | SIGNED | 54,954 | 0,000 | -0,632 | 54,954 | 0/0 |
| 2019AugSep | ABS | 54,954 | 0,000 | -0,632 | 54,978 | 0/0 |
| 2019AugSep | RANGE | 55,040 | -0,513 | -0,896 | 55,428 | 10/8 |
| 2019AugSep | CHANGE | 54,954 | 0,000 | -0,632 | 54,954 | 0/0 |
| 2019AugSep | ROT | 54,954 | 0,000 | -0,632 | 55,027 | 0/0 |
| 2019AugSep | ABS-ROT | 54,954 | 0,000 | -0,632 | 54,954 | 0/0 |
| 2019AugSep | LAG1 | 54,954 | 0,000 | -0,632 | 55,216 | 0/0 |
| 2019AugSep | LAG7 | 54,954 | 0,000 | -0,632 | 56,154 | 0/0 |
| 2019NovDec | LAST | 57,019 | — | — | — | — |
| 2019NovDec | COUNT8 | 57,022 | — | — | — | — |
| 2019NovDec | SIGNED | 57,019 | 0,000 | -0,157 | 57,019 | 0/0 |
| 2019NovDec | ABS | 57,019 | 0,000 | -0,157 | 57,019 | 0/0 |
| 2019NovDec | RANGE | 56,244 | -1,298 | -1,363 | 57,019 | 5/15 |
| 2019NovDec | CHANGE | 57,019 | 0,000 | -0,157 | 57,019 | 0/0 |
| 2019NovDec | ROT | 57,019 | 0,000 | -0,157 | 57,019 | 0/0 |
| 2019NovDec | ABS-ROT | 57,019 | 0,000 | -0,157 | 57,019 | 0/0 |
| 2019NovDec | LAG1 | 57,019 | 0,000 | -0,157 | 57,019 | 0/0 |
| 2019NovDec | LAG7 | 57,019 | 0,000 | -0,157 | 57,019 | 0/0 |

La quasi-totalité des variations grammaticales produit des mots différents mais aucune décision différente : 14/16 résultats exactement LAST. SIGNED, ABS, CHANGE, ROT, ABS-ROT, LAG1 et LAG7 identiques à LAST aux deux fenêtres malgré supports 1 335/1 335 et jusqu'à 1 011 codes différents. Signé contre rotation : 985/994 codes discordants, zéro bascule. Le seul RANGE modifie 18 puis 20 décisions, réparations exclusivement classe 0, dégâts classe 1 (10R/8D puis 5R/15D), BA 55,040 puis 56,244, bornes −0,513/−1,298 vs LAST et −0,896/−1,363 vs COUNT. Le plafond dual maximal 56,154 sur LAG7 ancien correspond à BA réelle 54,954 ; récent tous plafonds dual égaux à LAST 57,019. Aucun candidat atteint 60 % ni borne positive simultanément vs deux témoins. Aucun motif de prolonger par retune des seuils. Les rotations sont des contrôles structurels internes, pas un p-value de permutation. CUT gelé 55,308 % n'est pas apparié, ne pas conclure de supériorité.

## Vérification

Code [run.py](run.py), [protocole](PROTOCOL.md), [agrégats](results.json), 6 561 fixtures dont 4 788 rotations distinctes, 364 contrôles de préfixe, deux exécutions CPU 3,418 s et 3,101 s, résultats octet pour octet identiques (SHA-256 eae4aef47dcfe0f66002e4f7cfb730a7e62aaa53c92605181e7bc9297fafd62d pour sortie formatée locale). Pas de validation indépendante ni prix, données brutes, poids, prévisions individuelles ou extrapolation financière. Pas de passage en production.
