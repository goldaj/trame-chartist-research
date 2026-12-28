# Âge relatif des extrêmes de clôture des pairs J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/1a02da150b67bf23b9fa9639a0819fb9b0499111/results/experiments/20261228_world_d1_peer_extreme_age/PROTOCOL.md). 64 évaluations, 729 fixtures, 30 vérifications particulières de renversement pour extrêmes uniques. 348/713 TRAIN, 365/731 DEV, 16 SHA256 sources vérifiées. L'âge compare le temps depuis dernier maximum et minimum de clôture sur 16 jours. DIST compare le dernier niveau à la moyenne géométrique des deux extrêmes, par fractions exactes sans logarithme. REC ne retient que différences d'âge ≥8; pas de choix de seuil sur résultats. 

| Actif | DEV | LAST | COUNT | AGE | DIST | REC | OWN-AGE | REVERSE | LAG |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 50,024 | 49,659 | 53,647 | 52,932 | 50,307 | 51,803 |
| ETH | 2019 | 56,510 | 53,396 | 54,582 | 53,169 | 55,139 | 54,102 | 54,582 | 54,864 |
| XRP | 2019 | 58,100 | 56,689 | 58,605 | 55,151 | 57,504 | 58,107 | 58,605 | 56,991 |
| LTC | 2019 | 53,709 | 53,724 | 53,011 | 51,351 | 49,887 | 53,686 | 53,281 | 54,962 |
| BTC | 2020–21 | 57,362 | 59,011 | 53,200 | 55,539 | 52,533 | 55,312 | 53,200 | 52,091 |
| ETH | 2020–21 | 55,271 | 55,506 | 55,395 | 54,760 | 52,660 | 53,459 | 55,395 | 55,451 |
| XRP | 2020–21 | 56,684 | 57,538 | 55,228 | 56,188 | 53,279 | 55,586 | 55,228 | 56,317 |
| LTC | 2020–21 | 53,245 | 51,533 | 54,028 | 53,455 | 52,715 | 54,328 | 54,028 | 54,667 |

BA en %. BTC récent AGE 53,200 vs COUNT 59,011, borne -8,736 pp, 121 R/145 H, −24 correctes nettes. AGE diffère de DIST 246/731 et LAG 103/731, DIST 55,539, REC 52,533. Pas de transport. LTC LAG 54,667 vs COUNT 51,533, borne +0,500 pp mais −1,282 pp contre LAST ; en 2019 sous borne vs COUNT, pas de signal confirmé.

## Le témoin renversé est en fait quasi-alias

Avec extrêmes uniques, inverser les 16 clôtures échange exactement l'ordre de leurs âges. Les deux votes AGE/REVERSE sont donc opposés, et le dictionnaire symétrique peut en absorber le renommage. BTC récent les votes diffèrent 731/731 mais sont **exactement opposés**, 0 décision changée. Même constat pour ETH, XRP et LTC sur 2020/21 (2 924/2 924 votes opposés, 0 décision changée) ; en 2019 6 votes ne satisfont pas l'identité, 2 décisions changent au total. Les égalités d'extrême peuvent rompre la symétrie du dernier ancrage. Le renversement n'est donc pas une véritable ablation d'AGE ; les témoins pertinents sont DIST, LAG et COUNT. Le test d'AGE reste négatif à leur comparaison. L'âge non nul chez tous les pairs (et vote total sur trois presque toujours impair) n'est pas preuve d'information directionnelle.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Python/NumPy, un thread CPU. Archives Bitstamp historiques déjà qualifiées pour étude non commerciale, aucune acquisition supplémentaire ni export brut. Pas de preuve indépendante de première réception réelle; heures de clôture UTC conventionnelles. Cohorte de TRAIN légèrement différente de lot COUNT complet, TWIN non apparié. Réserve fermée, pas de promotion.
