# Renouvellement d'un panier top3 d'amplitudes — J1

**Verdict : non promu.** [Protocole et code gelés avant calcul](https://github.com/goldaj/trame-chartist-research/tree/d2416bda45a4c677ed8e2ed20182a258c6b74a6e/results/experiments/20261230_d1_extreme_basket_turnover). Le renouvellement des événements extrêmes est une propriété mesurable mais ne se traduit pas par une anticipation robuste. 48 nouveaux scores et 24 rejeux du [parent top3](../20261230_d1_top3_amplitude_tie_certificate/REPORT.md), parité BA 24/24. Aucun accès à 2022–26.

## Validation des invariants et renouvellement

Sur 19 683 mots ternaires de 9, cardinalité du remplacement ≤1, conservation de somme des signes, symétrie par inversion, invariance échelle. 13 419 renouvellements, dont 12 825 entrées seules et 594 entrées avec expiration ; mode expiration/remplacement ancien non représenté sur ce domaine discret (et non déclaré impossible sur marché). Départage récent vs ancien fait différer PAIR sur 14 616/19 683 fixtures, contrairement au marché. Neuf rotations à amplitudes uniques donnent égalité des deux départages. 116 préfixes recalculés exactement sans suffixe. Sur les fenêtres marché : 0 divergences PAIR vs OLD-PAIR sur 2557 origines. Volontairement aucune modification de quantification.

## BTC récent (2020–21), 731 jours

| Règle | BA % | Borne gain LAST (pp) | Borne gain COUNT8 (pp) | Dual | R/D vs LAST | Plafond libre % | Plafond dual % |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | — | — | — | — | — | — |
| COUNT8 | 52,992 | — | — | — | — | — | — |
| SUM-CERT | 48,337 | -13,362 | -8,287 | 731 | 188/245 | 57,362 | 57,362 |
| RUN-CERT | 54,923 | -5,668 | -1,209 | 731 | 82/94 | 57,362 | 57,362 |
| CHANGE | 53,387 | -6,848 | -2,710 | 731 | 107/116 | 57,362 | 57,362 |
| DELTA | 52,755 | -7,956 | -3,164 | 716 | 145/152 | 57,362 | 57,362 |
| PAIR | 55,780 | -4,130 | -0,075 | 678 | 64/68 | 57,362 | 57,362 |
| MODE | 54,356 | -5,138 | -1,835 | 731 | 50/71 | 57,362 | 57,362 |
| JOINT | 52,355 | -8,278 | -3,852 | 579 | 87/121 | 58,453 | 57,497 |
| OLD-PAIR | 55,780 | -4,130 | -0,075 | 678 | 64/68 | 57,362 | 57,362 |
| ROT-PAIR | 51,433 | -9,826 | -4,339 | 731 | 128/175 | 57,821 | 57,821 |
| LAG7-PAIR | 51,607 | -9,001 | -4,783 | 731 | 84/122 | 57,362 | 57,362 |

422/731 paniers changés (57,73 %) ; modes stable 309, entrée seule 149, entrée et expiration 121, expiration et remplacement ancien 152. PAIR répare 64 cas et en dégrade 68, classe 0 9R/53D, classe 1 55R/15D. PAIR et OLD-PAIR ont les mêmes décisions ici ; le seuil de support ne fait pas gagner la direction. Le plafond dual PAIR est exactement LAST. JOINT relève faiblement le plafond dual à 57,497 %, sans améliorer le score réel. Les témoins temporels échouent également en période récente.

## Six fenêtres appariées

| Année | LAST | COUNT8 | SUM-CERT | RUN-CERT | CHANGE | DELTA | PAIR | MODE | JOINT | OLD | ROT | LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 48,078 | 46,185 | 44,059 | 43,576 | 45,821 | 44,956 | 44,209 | 45,821 | 48,678 | 49,390 |
| 2016 | 46,932 | 54,954 | 49,212 | 51,474 | 47,042 | 47,170 | 46,410 | 45,870 | 46,996 | 46,410 | 46,071 | 48,260 |
| 2017 | 53,403 | 49,180 | 54,327 | 54,015 | 50,484 | 50,347 | 47,750 | 51,236 | 49,639 | 47,750 | 56,199 | 49,869 |
| 2018 | 55,632 | 51,347 | 51,906 | 52,143 | 51,173 | 49,354 | 55,816 | 53,498 | 54,804 | 55,816 | 48,869 | 53,666 |
| 2019 | 48,995 | 50,239 | 49,510 | 53,992 | 47,745 | 48,912 | 49,624 | 55,221 | 54,476 | 49,624 | 50,807 | 47,716 |
| 2020–21 | 57,362 | 52,992 | 48,337 | 54,923 | 53,387 | 52,755 | 55,780 | 54,356 | 52,355 | 55,780 | 51,433 | 51,607 |

1/48 alias décisionnel LAST, 2/48 bornes positives LAST, 3/48 COUNT8 ; seul MODE 2019 est positif contre les deux (55,221 %, mais 54,356 % récent et borne négative). Aucun score ≥60 %, maximum 56,199 % (2017, ROT-PAIR). JOINT 2019 plafond libre 60,844 %, dual 59,815 % ; témoins d'ordre ne confirment pas de gain durable. Les références gelées CUT H1 55,308 % et TWIN J1 56,317 % ne sont pas rejouées sur ces dates faute de vecteurs exacts. La capacité rétrospective n'est pas une règle d'activation.

## Reproduction

CSV Bitstamp D1 strictement lignes 1–3654 (2012–21, FNV 8bc16902c74ab2e0), dates alignées, même limite d'accès. Deux exécutions JS V8 indépendantes donnent JSON agrégé identique : 6.963s et 6.696s ; FNV-1a 64 `ff10b4ca36ccddc5` sur JSON sans LF terminal. 1000 blocs bootstrap de 30 jours par fenêtre; graines parent. Une CPU, budget 60s. `node run.js <CSV-2012-2021-préfixe>` sur Node compatible BigInt ; ici exécution dans isolate V8. Aucune donnée individuelle, aucun accès au bot, aucune conclusion de rentabilité. Laisser cette famille non promue sans retuning.
