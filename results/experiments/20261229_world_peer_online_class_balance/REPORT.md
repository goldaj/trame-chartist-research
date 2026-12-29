# Équilibrage causal des classes du routeur des pairs

**Résultat intéressant à 2020/21, pas de promotion.** BTC EXACT-ONLINE-BAL 58,891 % vs LAST 57,362 %, borne inférieure appariée +0,178 pp. Échec de transport sur 2019 et avantage non établi contre le routeur brut, le modèle PEER et le poids fixe. Ne pas appeler ce résultat une confirmation de 60 %.

Protocole avant analyse `72a3b865fdbf4eabc440961517816dd291f04cab`, 16/16 SHA, 257 contrôles (mutation causale, cas déséquilibré), 184 préfixes. 112 scores + 8 oracles, dont 72 scores et 8 oracles rejoués, 40 nouveaux. Deux replays 3,70 et 3,88 s, résultats identiques SHA-256 `ed08e34d90eb186926f66557f4ee3de08ace013a7d0ab6cd5561042af75ffcbe`. Les décodeurs LAST et PEER sont gelés ; les retours entraînent uniquement le routeur après résolution réelle, pas les prévisions antérieures.


## BTC 2019–2019 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 51,005 | 0 | 0 | 0,000 | -2,698 | -2,698 | -5,549 |
| PEER-SIGN | 52,368 | 48 | 43 | -3,054 | -2,354 | -2,354 | 0,000 |
| ALL-RAW | 49,974 | 17 | 21 | -3,753 | -3,476 | -3,476 | -5,479 |
| LAST-RAW | 50,108 | 11 | 14 | -2,493 | -2,994 | -2,994 | -6,097 |
| EXACT-RAW | 51,521 | 13 | 11 | -1,689 | 0,000 | 0,000 | -4,503 |
| ALL-WEIGHTED | 49,974 | 17 | 21 | -3,753 | -3,476 | -3,476 | -5,479 |
| LAST-WEIGHTED | 50,108 | 11 | 14 | -2,493 | -2,994 | -2,994 | -6,097 |
| EXACT-WEIGHTED | 51,521 | 13 | 11 | -1,689 | 0,000 | 0,000 | -4,503 |
| LAG-WEIGHTED | 49,011 | 1 | 8 | -3,447 | -4,917 | -4,917 | -7,341 |
| ALL-ONLINE-BAL | 49,974 | 16 | 20 | -3,524 | -3,387 | -3,387 | -5,698 |
| LAST-ONLINE-BAL | 49,758 | 16 | 21 | -4,116 | -4,123 | -4,123 | -5,256 |
| EXACT-ONLINE-BAL | 51,022 | 10 | 10 | -2,202 | -1,538 | -1,538 | -5,229 |
| EXACT-FROZEN-CAL-BAL | 51,005 | 0 | 0 | 0,000 | -2,698 | -2,698 | -5,549 |
| LAG-ONLINE-BAL | 50,440 | 0 | 2 | -1,205 | -3,326 | -3,326 | -6,275 |

## BTC 2020–2021 (731 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57,362 | 0 | 0 | 0,000 | -2,594 | -2,594 | -3,215 |
| PEER-SIGN | 56,740 | 86 | 89 | -3,929 | -3,788 | -3,788 | 0,000 |
| ALL-RAW | 57,086 | 0 | 2 | -0,824 | -2,743 | -2,743 | -3,501 |
| LAST-RAW | 56,528 | 34 | 34 | -2,303 | -2,834 | -2,834 | -2,989 |
| EXACT-RAW | 58,094 | 35 | 28 | -1,040 | 0,000 | 0,000 | -1,186 |
| ALL-WEIGHTED | 57,086 | 0 | 2 | -0,824 | -2,743 | -2,743 | -3,501 |
| LAST-WEIGHTED | 56,528 | 34 | 34 | -2,303 | -2,834 | -2,834 | -2,989 |
| EXACT-WEIGHTED | 58,094 | 35 | 28 | -1,040 | 0,000 | 0,000 | -1,186 |
| LAG-WEIGHTED | 55,928 | 34 | 38 | -3,202 | -4,411 | -4,411 | -4,186 |
| ALL-ONLINE-BAL | 57,086 | 0 | 2 | -0,824 | -2,743 | -2,743 | -3,501 |
| LAST-ONLINE-BAL | 56,611 | 2 | 7 | -1,650 | -3,135 | -3,135 | -3,791 |
| EXACT-ONLINE-BAL | 58,891 | 27 | 16 | 0,178 | -0,102 | -0,102 | -0,700 |
| EXACT-FROZEN-CAL-BAL | 57,362 | 0 | 0 | 0,000 | -2,594 | -2,594 | -3,215 |
| LAG-ONLINE-BAL | 57,062 | 0 | 2 | -0,629 | -2,771 | -2,771 | -3,450 |

## ETH 2019–2019 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 56,510 | 0 | 0 | 0,000 | 0,316 | 0,316 | 0,562 |
| PEER-SIGN | 52,593 | 32 | 44 | -7,376 | -5,135 | -5,135 | 0,000 |
| ALL-RAW | 55,031 | 3 | 8 | -2,639 | -1,254 | -1,254 | -1,055 |
| LAST-RAW | 55,178 | 10 | 14 | -3,036 | -0,616 | -0,616 | -0,152 |
| EXACT-RAW | 54,404 | 6 | 13 | -4,204 | 0,000 | 0,000 | -1,006 |
| ALL-WEIGHTED | 55,031 | 3 | 8 | -2,639 | -1,254 | -1,254 | -1,055 |
| LAST-WEIGHTED | 55,178 | 10 | 14 | -3,036 | -0,616 | -0,616 | -0,152 |
| EXACT-WEIGHTED | 54,404 | 6 | 13 | -4,204 | 0,000 | 0,000 | -1,006 |
| LAG-WEIGHTED | 55,599 | 3 | 6 | -1,938 | -0,541 | -0,541 | -0,372 |
| ALL-ONLINE-BAL | 56,226 | 0 | 1 | -0,852 | 0,141 | 0,141 | 0,255 |
| LAST-ONLINE-BAL | 55,638 | 1 | 4 | -1,820 | -0,150 | -0,150 | -0,110 |
| EXACT-ONLINE-BAL | 55,031 | 3 | 8 | -3,039 | -0,423 | -0,423 | -0,315 |
| EXACT-FROZEN-CAL-BAL | 56,510 | 0 | 0 | 0,000 | 0,316 | 0,316 | 0,562 |
| LAG-ONLINE-BAL | 55,942 | 0 | 2 | -1,471 | -0,560 | -0,560 | -0,286 |

## ETH 2020–2021 (731 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 55,271 | 0 | 0 | 0,000 | -1,686 | -1,839 | -4,521 |
| PEER-SIGN | 57,646 | 73 | 65 | 0,184 | -0,642 | -0,784 | 0,000 |
| ALL-RAW | 55,271 | 0 | 0 | 0,000 | -1,686 | -1,839 | -4,521 |
| LAST-RAW | 56,611 | 12 | 1 | 0,519 | -0,029 | -0,161 | -3,174 |
| EXACT-RAW | 56,141 | 13 | 6 | 0,107 | 0,000 | -0,366 | -3,624 |
| ALL-WEIGHTED | 55,271 | 0 | 0 | 0,000 | -1,686 | -1,839 | -4,521 |
| LAST-WEIGHTED | 56,736 | 13 | 1 | 0,613 | 0,056 | -0,029 | -3,041 |
| EXACT-WEIGHTED | 56,266 | 14 | 6 | 0,160 | 0,000 | 0,000 | -3,489 |
| LAG-WEIGHTED | 55,271 | 0 | 0 | 0,000 | -1,686 | -1,839 | -4,521 |
| ALL-ONLINE-BAL | 55,160 | 5 | 7 | -0,790 | -2,045 | -2,167 | -4,418 |
| LAST-ONLINE-BAL | 56,611 | 12 | 1 | 0,519 | -0,029 | -0,161 | -3,174 |
| EXACT-ONLINE-BAL | 56,404 | 18 | 10 | 0,264 | -0,232 | -0,404 | -3,269 |
| EXACT-FROZEN-CAL-BAL | 55,271 | 0 | 0 | 0,000 | -1,686 | -1,839 | -4,521 |
| LAG-ONLINE-BAL | 55,271 | 0 | 0 | 0,000 | -1,686 | -1,839 | -4,521 |

## XRP 2019–2019 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 58,100 | 0 | 0 | 0,000 | 0,885 | 1,299 | -1,278 |
| PEER-SIGN | 56,267 | 42 | 44 | -4,955 | -0,807 | -0,798 | 0,000 |
| ALL-RAW | 56,267 | 42 | 44 | -4,955 | -0,807 | -0,798 | 0,000 |
| LAST-RAW | 56,923 | 39 | 38 | -3,994 | 0,580 | 0,018 | -0,458 |
| EXACT-RAW | 54,367 | 21 | 31 | -6,901 | 0,000 | -2,644 | -4,255 |
| ALL-WEIGHTED | 56,131 | 23 | 27 | -5,082 | -1,153 | -1,252 | -1,979 |
| LAST-WEIGHTED | 54,962 | 17 | 26 | -6,125 | -2,312 | -1,639 | -3,863 |
| EXACT-WEIGHTED | 54,563 | 12 | 23 | -5,762 | -2,110 | 0,000 | -4,119 |
| LAG-WEIGHTED | 56,855 | 1 | 6 | -2,285 | -0,512 | -0,297 | -2,556 |
| ALL-ONLINE-BAL | 55,875 | 22 | 27 | -5,454 | -1,466 | -1,404 | -2,300 |
| LAST-ONLINE-BAL | 55,256 | 17 | 25 | -5,486 | -1,962 | -1,097 | -3,309 |
| EXACT-ONLINE-BAL | 55,407 | 13 | 21 | -5,230 | -1,115 | 0,256 | -3,421 |
| EXACT-FROZEN-CAL-BAL | 58,100 | 0 | 0 | 0,000 | 0,885 | 1,299 | -1,278 |
| LAG-ONLINE-BAL | 56,599 | 1 | 7 | -2,697 | -0,876 | -0,527 | -3,063 |

## XRP 2020–2021 (731 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 56,684 | 0 | 0 | 0,000 | -1,491 | -1,655 | -1,261 |
| PEER-SIGN | 55,998 | 71 | 82 | -2,941 | -3,046 | -3,175 | 0,000 |
| ALL-RAW | 56,465 | 14 | 17 | -0,939 | -1,950 | -2,207 | -1,344 |
| LAST-RAW | 56,495 | 16 | 19 | -1,168 | -1,785 | -2,005 | -1,248 |
| EXACT-RAW | 56,908 | 26 | 27 | -1,051 | 0,000 | -1,474 | -0,981 |
| ALL-WEIGHTED | 56,684 | 0 | 0 | 0,000 | -1,491 | -1,655 | -1,261 |
| LAST-WEIGHTED | 57,110 | 10 | 6 | -0,334 | -1,195 | -1,058 | -0,665 |
| EXACT-WEIGHTED | 57,150 | 21 | 18 | -0,897 | -1,020 | 0,000 | -0,766 |
| LAG-WEIGHTED | 54,634 | 39 | 49 | -4,256 | -4,717 | -4,895 | -3,751 |
| ALL-ONLINE-BAL | 56,684 | 0 | 0 | 0,000 | -1,491 | -1,655 | -1,261 |
| LAST-ONLINE-BAL | 56,493 | 4 | 5 | -0,879 | -1,716 | -1,705 | -1,383 |
| EXACT-ONLINE-BAL | 57,433 | 23 | 19 | -0,518 | -0,197 | -0,500 | -0,425 |
| EXACT-FROZEN-CAL-BAL | 56,684 | 0 | 0 | 0,000 | -1,491 | -1,655 | -1,261 |
| LAG-ONLINE-BAL | 55,898 | 4 | 9 | -1,739 | -2,423 | -2,832 | -2,017 |

## LTC 2019–2019 (365 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 53,709 | 0 | 0 | 0,000 | -1,421 | -2,598 | -3,799 |
| PEER-SIGN | 54,332 | 41 | 38 | -3,001 | -0,287 | -1,889 | 0,000 |
| ALL-RAW | 54,332 | 41 | 38 | -3,001 | -0,287 | -1,889 | 0,000 |
| LAST-RAW | 54,294 | 36 | 33 | -2,278 | -0,012 | -1,523 | -1,509 |
| EXACT-RAW | 52,740 | 21 | 24 | -3,470 | 0,000 | -2,473 | -3,425 |
| ALL-WEIGHTED | 54,332 | 41 | 38 | -3,001 | -0,287 | -1,889 | 0,000 |
| LAST-WEIGHTED | 54,294 | 36 | 33 | -2,278 | -0,012 | -1,523 | -1,509 |
| EXACT-WEIGHTED | 54,129 | 21 | 19 | -2,066 | 0,532 | 0,000 | -2,140 |
| LAG-WEIGHTED | 49,865 | 16 | 30 | -6,894 | -5,991 | -7,653 | -7,933 |
| ALL-ONLINE-BAL | 54,332 | 41 | 38 | -3,001 | -0,287 | -1,889 | 0,000 |
| LAST-ONLINE-BAL | 54,294 | 36 | 33 | -2,278 | -0,012 | -1,523 | -1,509 |
| EXACT-ONLINE-BAL | 54,407 | 21 | 18 | -1,819 | 0,794 | 0,000 | -1,802 |
| EXACT-FROZEN-CAL-BAL | 54,317 | 30 | 27 | -2,155 | -0,027 | -1,345 | -1,750 |
| LAG-ONLINE-BAL | 49,827 | 13 | 27 | -6,593 | -6,247 | -7,804 | -8,522 |

## LTC 2020–2021 (731 jours)

| Bras | BAcc % | Réparations vs LAST | Dommages | Borne inf. vs LAST (pp) | vs EXACT brut | vs EXACT pondéré fixe | vs PEER |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 53,245 | 0 | 0 | 0,000 | -1,804 | -2,254 | -1,094 |
| PEER-SIGN | 51,973 | 63 | 79 | -3,533 | -2,714 | -3,703 | 0,000 |
| ALL-RAW | 51,973 | 63 | 79 | -3,533 | -2,714 | -3,703 | 0,000 |
| LAST-RAW | 52,285 | 58 | 71 | -3,107 | -2,296 | -3,320 | -0,348 |
| EXACT-RAW | 53,075 | 42 | 47 | -2,084 | 0,000 | -2,157 | -0,601 |
| ALL-WEIGHTED | 52,359 | 41 | 52 | -2,897 | -2,107 | -3,329 | -1,125 |
| LAST-WEIGHTED | 53,677 | 39 | 39 | -1,410 | -0,355 | -1,486 | 0,174 |
| EXACT-WEIGHTED | 54,019 | 36 | 33 | -0,796 | -0,208 | 0,000 | 0,435 |
| LAG-WEIGHTED | 54,641 | 60 | 44 | -0,571 | -0,970 | -1,760 | 0,054 |
| ALL-ONLINE-BAL | 51,973 | 63 | 79 | -3,533 | -2,714 | -3,703 | 0,000 |
| LAST-ONLINE-BAL | 52,612 | 54 | 64 | -2,542 | -1,825 | -2,856 | -0,554 |
| EXACT-ONLINE-BAL | 53,661 | 38 | 38 | -1,161 | -0,333 | -0,895 | 0,076 |
| EXACT-FROZEN-CAL-BAL | 50,509 | 41 | 67 | -4,681 | -4,432 | -5,364 | -2,510 |
| LAG-ONLINE-BAL | 54,671 | 58 | 42 | -0,487 | -0,745 | -1,578 | 0,229 |

### Lecture
- BTC récent : EXACT-ONLINE-BAL +1,529 pp vs LAST (27 corrections, 16 dommages) et +0,797 pp vs EXACT brut/pondéré fixe (58,094 %), borne vs brut −0,102 pp, vs PEER −0,700 pp. Le témoin figé après CAL ne bascule pas. En 2019 : 51,022 contre LAST 51,005, borne −2,202 pp, sous PEER (52,368) et EXACT brut (51,521). LAG récent57,062, sous LAST ; le contexte apporte une amélioration descriptive face au lag, pas une preuve indépendante. Ce test n'isole pas une cause économique et ne sélectionne aucun poids selon le score de TEST.
- ETH récent EXACT-ONLINE-BAL 56,404 %, borne +0,264 vs LAST, mais inférieur à PEER57,646 et LAST-ONLINE-BAL56,611 (même score que LAST-RAW précédent). En 2019 sous LAST. XRP récent57,433 contre56,684, borne −0,518. LTC 2019 +0,794 pp de borne vs brut, mais pas vs LAST ; récent53,661 sous LAG-ONLINE-BAL54,671.
- Les effectifs cumulatifs de classe, calculés à l'origine sur les cibles résolues, constituent un changement causal de décodage. La fenêtre récente, déjà explorée, ne peut servir seule de validation. Contrôle futur : stabilité de cette règle exacte à budget et support comparables, sans choisir le seuil sur le résultat ; contrôle des bascules par classe, état de CAL et nombre de décisions restaurées. Aucun accès à la réserve 2022–26, aucun rendement ou ordre, aucun seuil retuné.
