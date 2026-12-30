# Flux de rang aux frontières — J1

**Verdict : non promu.** [Protocole et code gelés avant calcul](https://github.com/goldaj/trame-chartist-research/tree/0828a75ab580097daf997cb75a82ef3d5d2d9f6d/results/experiments/20261230_d1_rank_boundary_flux). L'ordre des entrées/sorties contient une capacité rétrospective distincte de la sélection top3 ; la décision causale n'en bénéficie pas. 48 nouveaux scores et 24 rejeux, parité BA des quatre témoins parent 24/24. Réserve 2022–26 fermée.

## Contrôles de représentation

Sur 19 683 mots ternaires de neuf éléments, l'identité de concordance signée de Kendall (variation = r(entrant)+r(expirant)−14) est exacte. Le flux testé est au contraire leur différence. L'invariance par échelle positive, la réflexion des valeurs et l'échange des bords passent. Flux absolu non nul sur 8 748 fixtures (4 374 de chaque signe, 10 935 nuls) ; classes signée et absolue différentes sur 10 626. Les champs historiques `changed,expired,incoming,both` du script comptent respectivement les flux absolus non nuls, négatifs, positifs et nuls, **pas** des renouvellements de panier. 116 préfixes recalculés, résultats identiques sans suffixe. Sur les 731 origines récentes, cases de flux absolu 140/138/176/134/143 ; 460 codes absolus/signés différents. REV-FLUX est une permutation exacte de l'alphabet ABS-FLUX, décisions identiques 6/6 fenêtres.

## BTC récent (2020–21)

| Règle | BA % | Borne gain LAST (pp) | Borne gain COUNT8 (pp) | Dual | R/D vs LAST | Plafond libre % | Plafond dual % |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — | — | — |
| SUM-CERT | 48,337 | -13,362 | -8,287 | 731 | 188/245 | 57,362 | 57,362 |
| RUN-CERT | 54,923 | -5,668 | -1,209 | 731 | 82/94 | 57,362 | 57,362 |
| ABS-FLUX | 51,518 | -9,412 | -5,586 | 731 | 106/141 | 57,362 | 57,362 |
| SIGNED-FLUX | 51,706 | -10,344 | -5,620 | 710 | 166/212 | 58,977 | 58,928 |
| ABS-PAIR | 50,670 | -10,591 | -6,014 | 663 | 128/176 | 57,632 | 57,632 |
| SIGNED-PAIR | 50,133 | -10,937 | -5,726 | 676 | 127/174 | 59,118 | 58,082 |
| JOINT | 52,881 | -7,839 | -3,086 | 629 | 148/162 | 58,621 | 58,621 |
| ROT-FLUX | 52,698 | -7,474 | -3,801 | 731 | 100/126 | 57,362 | 57,362 |
| LAG7-FLUX | 51,623 | -10,004 | -5,862 | 731 | 119/160 | 57,705 | 57,705 |
| REV-FLUX | 51,518 | -9,412 | -5,586 | 731 | 106/141 | 57,362 | 57,362 |

SIGNED-FLUX a un plafond dual de 58,928 %, mais 51,706 % réels et 166 réparations/212 dommages (classe 0 : 78R/73D ; classe 1 : 88R/139D). Le flux absolu, complètement soutenu, ne relève pas le plafond de LAST ; la composition JOINT ne dépasse pas COUNT8.

## Fenêtres appariées

| Fenêtre | LAST | COUNT8 | SUM-CERT | RUN-CERT | ABS-FLUX | SIGNED-FLUX | ABS-PAIR | SIGNED-PAIR | JOINT | ROT-FLUX | LAG7-FLUX | REV-FLUX |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:| 
| 2015 | 44,059 | 55,274 | 48,078 | 46,185 | 47,863 | 45,073 | 47,001 | 47,947 | 50,376 | 44,140 | 48,449 | 47,863 |
| 2016 | 46,932 | 54,954 | 49,212 | 51,474 | 46,722 | 48,013 | 48,434 | 50,549 | 49,789 | 50,852 | 48,141 | 46,722 |
| 2017 | 53,403 | 49,180 | 54,327 | 54,015 | 50,931 | 49,765 | 53,353 | 47,213 | 48,811 | 48,625 | 50,792 | 50,931 |
| 2018 | 55,632 | 51,347 | 51,906 | 52,143 | 49,127 | 51,578 | 49,713 | 52,685 | 48,785 | 51,915 | 45,860 | 49,127 |
| 2019 | 48,995 | 50,239 | 49,510 | 53,992 | 51,076 | 49,775 | 55,259 | 52,485 | 47,204 | 46,553 | 45,754 | 51,076 |
| 2020–21 | 57,362 | 52,992 | 48,337 | 54,923 | 51,518 | 51,706 | 50,670 | 50,133 | 52,881 | 52,698 | 51,623 | 51,518 |

5/48 bornes positives LAST et 1/48 COUNT8 ; unique double positive : ABS-PAIR en 2019, 55,259 %, bornes +1,098 et +1,188 pp, mais seulement 50,670 % en 2020–21. Maximum libre 61,511 %, dual 60,328 % pour ABS-PAIR en 2017 (318/365 dual, BA réelle 53,353 %). ROT-FLUX 2018 plafond dual 60,017 %, réel 51,915 %. Ces plafonds ne sont pas un score prévisible ; aucun des 48 candidats n'atteint 60 %, aucun alias LAST. CUT H1 55,308 % et TWIN J1 56,317 % descriptifs, vecteurs originaux non disponibles pour comparaison exacte. Ne pas retuner cette famille.

## Reproduction

CSV épinglé Bitstamp D1 strictement lignes 1–3654 (2012–21, FNV 8bc16902c74ab2e0), dates alignées. Deux exécutions indépendantes V8 de 7.615 et 7.576 s, JSON agrégé exact FNV-1a 64 `a8f315f54a7ad987` (sans LF terminal). `node run.js <CSV-2012-2021-préfixe>`, 1000 blocs bootstrap circulaires 30 jours par fenêtre, graines parent, CPU unique/budget 60s. Aucun prix, prédiction individuelle, ordre, accès au bot ou conclusion financière.
