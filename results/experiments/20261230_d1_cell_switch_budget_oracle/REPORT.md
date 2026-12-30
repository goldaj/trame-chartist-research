# Budget de changements de décisions par cellule (J+1)

**Diagnostic de capacité, pas un résultat prédictif.** Répond à l'idée de changer d'algorithme à chaque nouveau token, sans imposer une fréquence mensuelle. On connaît ici les vraies réponses pour mesurer la meilleure décision théoriquement possible par cellule répétée, sous un plafond global de changements. Puis on compare à des réponses volontairement déplacées.

Sur 2020–21 :
- COUNT8, 687/731 origines soutenues, 9 cellules admissibles. Oracle libre statique = LAST 57,362 %, 2 changements 59,213 %, 4 changements 60,478 %, 8 changements 62,644 %. En partant réellement des choix CAL : 49,484 % au budget zéro, 57,251 % à quatre et 60,322 % à huit.
- COMPACT, 608/731 origines soutenues, 8 cellules admissibles. Oracle libre statique 58,039 %, deux changements 60,036 %, quatre 61,547 %, huit 63,459 %. Partant des décisions CAL, 51,800 % au budget zéro, 59,332 % à quatre, 62,470 % à huit. Il faut donc plus de quatre et au plus huit changements **choisis avec les réponses connues**, pour ces bras et ce budget testé. Le résultat ne prédit pas quand ni où changer.
- Le passage de l'oracle fixe sous 60 à un oracle dynamique au-dessus de 60 est possible, mais ne prouve pas une dynamique exploitable. Pour 2019, huit changements ancrés donnent 60,377 % pour COMPACT, alors que les quatre rotations de réponse font toutes mieux (jusqu'à 66,877 %). Dans les 48 comparaisons fenêtre × partition × rotation, 39 plafonds ancrés à huit dépassent aussi 60 %, 20 dépassent ou égalent le plafond des vrais labels. En 2020–21, les quatre rotations sont en dessous des vrais plafonds, mais une rotation franchit 60 % pour chaque partition. Quatre témoins ne constituent pas une estimation robuste de significativité.

## Protocole, reproductibilité

[Protocole](PROTOCOL.md), préenregistré à `368c0ecb1e62f5fb0b6daf68f0a050ef0267e7e2`. BTC 2012–2021 uniquement ; TRAIN, CAL, MONITOR mêmes découpages que parent. LAST ajusté TRAIN et COUNT8 (12/12 BA identiques au parent). Partitions LAST × COUNT8 natif et LAST × COUNT ternaire × BPAIR × OVERLAP. Support ≥5 par classe en TRAIN **et** CAL ; hors support, LAST figé. Optimisation exacte par cellule, un coût pour chaque bascule de décision entre occurrences successives ; en mode ancré, le changement de décision par rapport au choix CAL est également compté. Convolution max-plus répartit le budget global entre les cellules. Le score optimise la BA avec les étiquettes MONITOR connues. Les rotations circulaires conservent le nombre d'étiquettes de chaque classe ; aucun ajustement sur la réserve 2022–2026. Aucune prédiction individuelle, aucun prix, aucun poids publié.

Contrôles : 442 fixtures exhaustives (mots jusqu'à longueur 6, initial libre/ancré, deux cellules) ; budget zéro égal au maximum analytique et au choix CAL, bornes monotones. 116 contrôles de préfixe des caractéristiques, 26825 fixtures historiques. Deux reprises JSON strictement identiques (0.322 / 0.316 s, FNV64 f40e276504ef5ae6). `node run.js <CSV BTC tronqué au 2021-12-31>` ; vérification FNV64 du corpus 8bc16902c74ab2e0. 600 évaluations oracle/contrôles et 12 reprises parent, ne pas compter les plafonds comme stratégies.

| MONITOR | Partition | Support origines | Cellules | Oracle libre BA % budgets 0/1/2/4/8 | Oracle ancré BA % budgets 0/1/2/4/8 | Max rotation, oracle ancré 8 (fraction) |
|---|---|---:|---:|---|---|---:|
| 2015 | COUNT8 | 357/365 | 10/13 | 58,816 / 59,780 / 60,694 / 62,523 / 65,514 | 57,668 / 59,381 / 60,345 / 62,174 / 65,149 | 0,637847 |
| 2015 | COMPACT | 310/365 | 7/20 | 54,227 / 56,206 / 57,402 / 59,647 / 62,904 | 48,449 / 51,476 / 53,699 / 57,190 / 60,512 | 0,641198 |
| 2016 | COUNT8 | 339/366 | 9/16 | 51,941 / 53,516 / 54,808 / 57,170 / 60,842 | 51,447 / 53,233 / 54,808 / 57,170 / 60,440 | 0,652198 |
| 2016 | COMPACT | 318/366 | 7/20 | 51,905 / 54,368 / 55,513 / 57,546 / 60,733 | 50,980 / 52,555 / 54,826 / 57,225 / 60,302 | 0,635073 |
| 2017 | COUNT8 | 322/365 | 9/15 | 58,055 / 59,453 / 60,375 / 62,402 / 65,751 | 45,018 / 49,075 / 53,067 / 57,875 / 63,308 | 0,646438 |
| 2017 | COMPACT | 320/365 | 8/19 | 58,609 / 59,945 / 61,434 / 63,707 / 65,966 | 51,776 / 54,647 / 56,998 / 60,529 / 65,044 | 0,648275 |
| 2018 | COUNT8 | 349/365 | 10/13 | 58,383 / 59,347 / 60,639 / 62,294 / 65,097 | 51,400 / 54,468 / 57,345 / 60,196 / 63,659 | 0,640701 |
| 2018 | COMPACT | 272/365 | 7/20 | 56,759 / 57,971 / 58,778 / 60,349 / 63,026 | 48,938 / 52,834 / 55,174 / 58,177 / 61,508 | 0,603232 |
| 2019 | COUNT8 | 315/365 | 8/14 | 54,745 / 56,556 / 58,300 / 61,175 / 65,628 | 46,984 / 50,257 / 52,849 / 57,387 / 63,405 | 0,654466 |
| 2019 | COMPACT | 311/365 | 10/23 | 53,647 / 55,424 / 57,185 / 59,645 / 63,352 | 45,803 / 49,528 / 51,539 / 55,094 / 60,377 | 0,668770 |
| 2020–21 | COUNT8 | 687/731 | 9/14 | 57,362 / 58,401 / 59,213 / 60,478 / 62,644 | 49,484 / 53,339 / 55,085 / 57,251 / 60,322 | 0,602449 |
| 2020–21 | COMPACT | 608/731 | 8/25 | 58,039 / 58,857 / 60,036 / 61,547 / 63,459 | 51,800 / 54,623 / 56,651 / 59,332 / 62,470 | 0,601378 |

Suite : **tester un déclencheur causal préenregistré** uniquement sur les cellules soutenues, à partir de nouvelles réponses réellement reçues, avec repli et coût de bascule. Comparer à l'immobilité, aux changements retardés et à leurs propres témoins. Ne pas utiliser les dates/changements optimaux de cet oracle en entrée du routeur ; aucune promotion.
