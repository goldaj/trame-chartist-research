# GRAM H+1 · les triangles des corps changent les codes mais pas la qualité

[Protocole avant essai](PROTOCOL.md), version `40e4a783f60893c05b7dd9183a9491e803939c35`. 16/16 SHA sources vérifiées, 4 215 TRAIN, 4 416 CAL hors fit, 1 335 origines communes par fenêtre. 25 137 fixtures, 364 contrôles de préfixe, deux replays exacts 3,882/3,585 s ; SHA-256 `3f08d9d8a2706fb5ecce77639cdb74c4e64b4fa59e61ab60440b1f2963c7a4d8`. 34 scores, 4/4 BA LAST/COUNT8 parent exactes ; 30 nouveaux. Réserve fermée.

| Tête | Août–septembre | Novembre–décembre |
|---|---:|---:|
| LAST | 54.954 % | 57.019 % |
| COUNT8 | 55.268 % | 57.022 % |
| PAIR | 54.954 % | 57.019 % |
| CHAIN | 54.954 % | 57.019 % |
| TRI | 54.774 % | 56.995 % |
| REL-CENTER | 54.954 % | 57.019 % |
| OLDER | 54.954 % | 57.019 % |
| SWAP | 54.774 % | 56.995 % |
| LEGAL | 54.774 % | 56.995 % |
| BPAIR | 54.954 % | 57.019 % |
| BCHAIN | 54.896 % | 56.662 % |
| BTRI | 54.200 % | 56.023 % |
| BCENTER | 54.954 % | 57.019 % |
| BOLDER | 55.161 % | 56.372 % |
| BSWAP | 54.200 % | 56.023 % |
| BLEGAL | 54.200 % | 56.023 % |
| DISJOINT-MASK | 54.954 % | 57.019 % |

**BTRI** 54,200/56,023 %, LAST 54,954/57,019 (84R99D puis80R95D, borne −2,487/−2,370 points), TRI 54,774/56,995 (borne BTRI vs TRI −2,177/−2,206). 750/735 codes différents de TRI sur 1 335, BPAIR vs PAIR 294/304, BOLDER vs BTRI 1 099/1 077. BTRI 23 états TRAIN, 23 observés, 1/2 occurrences inédites seulement ; BOLDER 31, 31 et 1/2 inédites. Donc la nouvelle géométrie des corps est effectivement distinguée et activée, mais pas prédictive dans ce contrôle. BSWAP et BLEGAL donnent exactement les mêmes décisions BTRI ; BCENTER et DISJOINT-MASK exactement LAST. Seulement six vecteurs distincts parmi 17 têtes à chaque fenêtre. BOLDER 55,161 % août–septembre avec 9R7D, borne −0,322, puis 56,372 %. Aucun des 30 nouveaux scores n'a une borne strictement positive vs LAST ; aucune promotion ou retouche des seuils. [Code](run.py) · [Agrégats](METRICS.json).
