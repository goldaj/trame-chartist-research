# H+1 · Les chaînes de Pareto distinguent les mots, pas un avantage transporté

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). 16 SHA, 4 215 origines TRAIN, 4 416 inutilisées, 1 335 + 1 335 TEST. 6 562 fixtures (6 561 mots et contrôle strict), 364 préfixes. 571 groupes de statistiques exactes de paires, 22 où les nombres de chaînes strictes diffèrent. Le résultat établit une distinction structurale avec ces statistiques, pas une capacité prédictive. Les 12 bras × 2 fenêtres donnent 24 scores, plus 6 oracles descriptifs. Un libellé de contraste a été corrigé après la première exécution pour expliciter MP et LAST-MP séparément, sans changement des bras ni prédictions ; deux replays finaux bit-identiques (SHA256 des agrégats bruts 6b0ec376906fb956a55276beb302492893f0fe1158278b9f1b60e3f2eab02d01).

| Bras | Août–sept. 2019 BA | Nov.–déc. 2019 BA | Borne basse vs LAST (A / B, pp) |
|---|---:|---:|---:|
| LAST | 54,954 | 57,019 | 0,000 / 0,000 |
| COUNT | 55,268 | 57,022 | 0,078 / -0,149 |
| MARG | 48,655 | 50,659 | -9,252 / -9,562 |
| PAIR | 50,007 | 49,313 | -7,850 / -10,757 |
| TRIP | 51,533 | 49,768 | -6,942 / -10,485 |
| MP | 50,172 | 49,795 | -7,858 / -10,111 |
| FULL | 51,538 | 50,110 | -6,537 / -9,773 |
| LAST-MP | 54,595 | 55,085 | -1,616 / -3,150 |
| LAST-FULL | 54,384 | 54,217 | -2,427 / -4,677 |
| LAST-TRIP | 54,675 | 56,704 | -0,745 / -0,759 |
| LAST-ROT | 55,156 | 55,662 | -1,393 / -3,008 |
| LAST-LAG | 54,311 | 54,139 | -2,157 / -4,372 |

Les chaînes existent sur 604 et 599 origines (classe de nombre non nulle). FULL emploie 41 codes différents dans TRAIN et chaque TEST, contre un alphabet nominal 729 ; LAST-FULL 82/1 458. Le contraste pur FULL−MP vaut +1,366/+0,315 pp, bornes −0,611/−1,910. Une fois LAST ajouté, LAST-FULL−LAST-MP vaut −0,211/−0,868 pp (bornes −1,750/−2,394) : 164/144 changements, 83R81D/67R77D, le déséquilibre des classes explique qu'un solde positif puisse correspondre à une BA moindre. Contre LAST, 119R124D et 88R125D. LAST-TRIP conserve davantage de décisions, mais reste en dessous de LAST (6R9D / 4R8D). Rotation non appariée exactement sur les paires et lag sont des témoins, pas des prédictions alternatives qualifiées. Aucune promotion ; ne pas retuner les catégories après ce test. Les deux axes sont issus de la même archive, sans preuve d'indépendance.

Oracle union 91,992 / 92,289 %, non prédictif ; même problème de multiplicité que les oracles précédents. Réserve fermée. Rejouer `OPENBLAS_NUM_THREADS=1 python run.py DOSSIER_2018S1 DOSSIER_2018Q3 DOSSIER_2018Q4 DOSSIER_2019`. Aucun prix ou résultat par origine publié.