# Projection ordinale de la clôture précédente et médiane des pairs — 31 décembre 2026

**Résultat négatif.** 48 nouvelles évaluations, 16 scores témoins reproduits à l'identique, 64 au total. Aucun candidat (ni comparateur décalé) avec borne relative positive à la fois contre LAST et COUNT ; zéro contre LAST seul ; deux contre COUNT sont deux alias exacts de LAST (ETH 2019). 18/48 exacts LAST ; aucun score ni cap en support ≥60 %. Maximum 58,100 % (XRP 2019, alias), cap maximum 58,778 % (XRP 2019 ORIGIN-RANK-LAG1, score 52,587 %). Aucune promotion.

- BTC ORIGIN-RANK 50,222 % puis 56,106 %, contre LAST 51,005 % puis 57,362 %, 41R/59D sur récent, borne −3,155 pp contre LAST et −3,718 contre COUNT (57,365 %), −2,512 contre LAG1 (56,636 %). 657/731 en support, oracle 57,362 %. MIGRATION récent 56,078 %, support513, cap LAST ; 45R/64D, borne −3,488 pp contre LAST, −3,940 contre COUNT, −0,925 contre LAG1 (54,378 %).
- OUTSIDE-CONTRAST donne les mêmes décisions que son témoin décalé dans toutes les fenêtres ; pour BTC, exact LAST et seulement 14/365 puis 15/731 codes différents entre variantes, contre 186/365 et 407/731 pour ORIGIN-RANK. Le faible effet d'un déplacement relatif des pairs ne justifie pas une conclusion générale d'absence de signal. Pour LTC 2020/21, l'écart de cap était suffisant à peine pour atteindre son score 53,690 %, 37R/30D et borne −0,873 pp vsLAST, identique au décalage. Le plafond de cellules n'est ni une prévision, ni un critère d'autorisation d'ouverture de la réserve.
- Contrairement à la rotation d'une ancre individuelle, le décalage emporte le triplet géométrique complet. Il conserve donc la faisabilité locale mais pas la distribution des régimes simultanés. Il ne s'agit pas d'une loi nulle indépendante. La fixture périodique initiale ne distinguait pas OUTSIDE-CONTRAST (0/6561). Un contrôle purement technique ajouté **après** lecture des scores, sans nouvel entraînement, [fixture complémentaire](fixture_outside.py), varie légalement les trois classes du prix précédent avec C=0 dans [-1,1] et pairs à majorité concordante : 2608/6561 codes distincts. Le canal n'est donc pas mathématiquement invariant ; la faible variation observée est spécifique à ce corpus et à cet alphabet.

[Protocole](PROTOCOL.md) gelé au commit c5e826ab760c464b26ddff3aabed0fe54ce95731, [code](run.py), [agrégats exhaustifs](summary.json). TWIN gelé 56,317 % descriptivement seulement, sans vecteurs appariés.

| Fenêtre | Bras | BA % | R/D LAST | Borne LAST pp | Borne COUNT pp | Support | Cap support % | Codes distincts vs lag |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019-2019 | LAST | 51,005 | — | — | — | — | — | — |
| BTC 2019-2019 | COUNT | 51,651 | — | — | — | — | — | — |
| BTC 2019-2019 | ORIGIN-RANK | 50,222 | 17/21 | -2,938 | -4,769 | 275 | 56,158 | 186 |
| BTC 2019-2019 | ORIGIN-RANK-LAG1 | 48,427 | 21/32 | -5,433 | -5,517 | 276 | 54,646 | 186 |
| BTC 2019-2019 | MIGRATION | 50,787 | 19/21 | -2,436 | -3,621 | 202 | 53,814 | 213 |
| BTC 2019-2019 | MIGRATION-LAG1 | 52,765 | 26/21 | -2,179 | -3,395 | 300 | 52,901 | 213 |
| BTC 2019-2019 | OUTSIDE-CONTRAST | 51,005 | 0/0 | 0,000 | -3,619 | 261 | 51,249 | 14 |
| BTC 2019-2019 | OUTSIDE-CONTRAST-LAG1 | 51,005 | 0/0 | 0,000 | -3,619 | 261 | 51,005 | 14 |
| BTC 2020-2021 | LAST | 57,362 | — | — | — | — | — | — |
| BTC 2020-2021 | COUNT | 57,365 | — | — | — | — | — | — |
| BTC 2020-2021 | ORIGIN-RANK | 56,106 | 41/59 | -3,155 | -3,718 | 657 | 57,362 | 407 |
| BTC 2020-2021 | ORIGIN-RANK-LAG1 | 56,636 | 37/50 | -2,250 | -2,801 | 588 | 57,362 | 407 |
| BTC 2020-2021 | MIGRATION | 56,078 | 45/64 | -3,488 | -3,940 | 513 | 57,362 | 494 |
| BTC 2020-2021 | MIGRATION-LAG1 | 54,378 | 32/62 | -4,648 | -5,255 | 656 | 57,617 | 494 |
| BTC 2020-2021 | OUTSIDE-CONTRAST | 57,362 | 0/0 | 0,000 | -2,303 | 641 | 57,362 | 15 |
| BTC 2020-2021 | OUTSIDE-CONTRAST-LAG1 | 57,362 | 0/0 | 0,000 | -2,303 | 638 | 57,362 | 15 |
| ETH 2019-2019 | LAST | 56,510 | — | — | — | — | — | — |
| ETH 2019-2019 | COUNT | 52,652 | — | — | — | — | — | — |
| ETH 2019-2019 | ORIGIN-RANK | 55,219 | 37/39 | -4,347 | -0,933 | 312 | 57,753 | 178 |
| ETH 2019-2019 | ORIGIN-RANK-LAG1 | 53,570 | 12/24 | -4,837 | -2,955 | 332 | 56,968 | 178 |
| ETH 2019-2019 | MIGRATION | 53,356 | 38/48 | -6,404 | -3,424 | 247 | 56,766 | 257 |
| ETH 2019-2019 | MIGRATION-LAG1 | 54,150 | 55/62 | -6,117 | -3,624 | 331 | 56,510 | 257 |
| ETH 2019-2019 | OUTSIDE-CONTRAST | 56,510 | 0/0 | 0,000 | 0,528 | 284 | 56,510 | 6 |
| ETH 2019-2019 | OUTSIDE-CONTRAST-LAG1 | 56,510 | 0/0 | 0,000 | 0,528 | 295 | 56,510 | 6 |
| ETH 2020-2021 | LAST | 55,271 | — | — | — | — | — | — |
| ETH 2020-2021 | COUNT | 57,356 | — | — | — | — | — | — |
| ETH 2020-2021 | ORIGIN-RANK | 53,473 | 34/56 | -3,549 | -6,297 | 643 | 55,271 | 413 |
| ETH 2020-2021 | ORIGIN-RANK-LAG1 | 54,098 | 37/38 | -3,247 | -5,467 | 684 | 55,462 | 413 |
| ETH 2020-2021 | MIGRATION | 54,772 | 76/84 | -3,079 | -5,624 | 491 | 55,576 | 467 |
| ETH 2020-2021 | MIGRATION-LAG1 | 53,778 | 108/122 | -4,543 | -6,529 | 660 | 56,254 | 467 |
| ETH 2020-2021 | OUTSIDE-CONTRAST | 55,271 | 0/0 | 0,000 | -4,131 | 606 | 55,271 | 9 |
| ETH 2020-2021 | OUTSIDE-CONTRAST-LAG1 | 55,271 | 0/0 | 0,000 | -4,131 | 624 | 55,271 | 9 |
| XRP 2019-2019 | LAST | 58,100 | — | — | — | — | — | — |
| XRP 2019-2019 | COUNT | 56,267 | — | — | — | — | — | — |
| XRP 2019-2019 | ORIGIN-RANK | 52,421 | 33/60 | -8,947 | -8,603 | 314 | 58,100 | 182 |
| XRP 2019-2019 | ORIGIN-RANK-LAG1 | 52,587 | 35/54 | -8,519 | -7,445 | 326 | 58,778 | 182 |
| XRP 2019-2019 | MIGRATION | 54,932 | 45/50 | -6,667 | -5,472 | 308 | 58,265 | 245 |
| XRP 2019-2019 | MIGRATION-LAG1 | 55,400 | 17/24 | -5,142 | -4,198 | 308 | 58,100 | 245 |
| XRP 2019-2019 | OUTSIDE-CONTRAST | 58,100 | 0/0 | 0,000 | -1,278 | 271 | 58,100 | 14 |
| XRP 2019-2019 | OUTSIDE-CONTRAST-LAG1 | 58,100 | 0/0 | 0,000 | -1,278 | 269 | 58,100 | 14 |
| XRP 2020-2021 | LAST | 56,684 | — | — | — | — | — | — |
| XRP 2020-2021 | COUNT | 55,998 | — | — | — | — | — | — |
| XRP 2020-2021 | ORIGIN-RANK | 54,145 | 99/106 | -5,482 | -4,440 | 643 | 56,684 | 387 |
| XRP 2020-2021 | ORIGIN-RANK-LAG1 | 52,829 | 79/109 | -7,167 | -6,649 | 663 | 56,684 | 387 |
| XRP 2020-2021 | MIGRATION | 53,770 | 80/112 | -5,739 | -4,855 | 587 | 56,684 | 470 |
| XRP 2020-2021 | MIGRATION-LAG1 | 57,260 | 29/28 | -1,094 | -0,959 | 614 | 57,260 | 470 |
| XRP 2020-2021 | OUTSIDE-CONTRAST | 56,684 | 0/0 | 0,000 | -1,261 | 613 | 56,684 | 13 |
| XRP 2020-2021 | OUTSIDE-CONTRAST-LAG1 | 56,684 | 0/0 | 0,000 | -1,261 | 610 | 56,684 | 13 |
| LTC 2019-2019 | LAST | 53,709 | — | — | — | — | — | — |
| LTC 2019-2019 | COUNT | 54,557 | — | — | — | — | — | — |
| LTC 2019-2019 | ORIGIN-RANK | 53,348 | 24/26 | -3,194 | -4,049 | 253 | 54,932 | 188 |
| LTC 2019-2019 | ORIGIN-RANK-LAG1 | 53,709 | 0/0 | 0,000 | -3,429 | 230 | 54,550 | 188 |
| LTC 2019-2019 | MIGRATION | 53,709 | 0/0 | 0,000 | -3,429 | 231 | 55,706 | 226 |
| LTC 2019-2019 | MIGRATION-LAG1 | 53,709 | 0/0 | 0,000 | -3,429 | 272 | 55,360 | 226 |
| LTC 2019-2019 | OUTSIDE-CONTRAST | 52,658 | 4/8 | -2,014 | -4,947 | 273 | 53,709 | 8 |
| LTC 2019-2019 | OUTSIDE-CONTRAST-LAG1 | 52,658 | 4/8 | -2,014 | -4,947 | 273 | 53,709 | 8 |
| LTC 2020-2021 | LAST | 53,245 | — | — | — | — | — | — |
| LTC 2020-2021 | COUNT | 51,372 | — | — | — | — | — | — |
| LTC 2020-2021 | ORIGIN-RANK | 51,995 | 53/56 | -3,925 | -2,927 | 546 | 53,512 | 393 |
| LTC 2020-2021 | ORIGIN-RANK-LAG1 | 53,245 | 0/0 | 0,000 | -0,458 | 470 | 53,525 | 393 |
| LTC 2020-2021 | MIGRATION | 53,245 | 0/0 | 0,000 | -0,458 | 545 | 56,150 | 453 |
| LTC 2020-2021 | MIGRATION-LAG1 | 53,245 | 0/0 | 0,000 | -0,458 | 524 | 53,877 | 453 |
| LTC 2020-2021 | OUTSIDE-CONTRAST | 53,690 | 37/30 | -0,873 | -0,280 | 609 | 53,690 | 7 |
| LTC 2020-2021 | OUTSIDE-CONTRAST-LAG1 | 53,690 | 37/30 | -0,873 | -0,280 | 608 | 53,690 | 7 |

## Reproduction
Python 3.12.16/NumPy 2.3.5, 16 SHA256 de fichiers natifs, fenêtres appariées UTC avec warmup. Un seul thread CPU, aucune dépense. `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018_19 BTC_2020_21 ETH_2018_19 ETH_2020_21 XRP LTC`. 175 géométries, 6561 mots (2772/2932/0 différences), 188 contrôles de préfixe. Deux exécutions identiques 1,850 et 1,777 s, SHA256 a01d50fd7030f84e31e7f8ff2723ea605ea788ad70ddc87cc4547e1faff57322. La fenêtre DEV reste exploratoire. Aucun cas individuel ou série brute publié, réserve 2022–26 fermée.
