# Rang relatif de volume et régime actif · J+1

Préenregistrement [`686e620005bcdabe4f0cf96a00b6c59781548d12`](https://github.com/goldaj/trame-chartist-research/commit/686e620005bcdabe4f0cf96a00b6c59781548d12). Train 148 journées communes, 2019 (365) puis 2020–2021 (731), BTC/ETH/XRP/LTC. Sources natives Bitstamp antérieures à 2022 : 16 SHA contrôlés, préfixes causaux 188, 32 376 fixtures, 152/152 BA de parents identiques au lot [duration](../20261229_world_peer_excursion_duration_rank/REPORT.md). Deux reprises exactes (16,693 et 17,249 s), SHA-256 du JSON canonique d'exécution b0ad60d01ee5e83a6f9297efb4e1245136b04251d38dd8cd955262bdfc902b7c. Réserve fermée. 224 évaluations au total, 72 nouvelles (neuf têtes × huit fenêtres).

Le rang relatif du volume est invariant par échelle positive au sein d'un actif ; le seuil médian fixé représente un proxy d'activité, pas des minutes actives. Les rangs de chaque pair sont doublés, les égalités reçoivent le rang moyen, les trois poids sont classés et somment à 12. ACTIVE-BODY/COUNT distinguent les jours où le rang courant de la cible est supérieur ou égal à 7 ; ACTIVE-LAG emploie le même seuil sept jours avant. Aucun accès aux volumes de t+1.

## Résultats

BA en %, R/D réparations/dégradations par rapport à LAST, b95 borne basse unilatérale en points (bootstrap circulaire 30 jours). Les comparaisons complètes, états et témoins sont dans [metrics.json](metrics.json).

### BTC 2019–2019

LAST 51,005 ; COUNT 51,651 ; RANGE 52,717 ; BODY 53,032. Régime actif 165/365 ; activité retardée différente sur 182; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 63/60/79/80/81. 26/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 49,092 | 26/34 | -5,940 | -5,839 | -7,022 |
| VOL-INVERSE | 51,270 | 23/23 | -2,325 | -2,112 | -3,947 |
| VOL-ROT | 51,602 | 32/31 | -3,360 | -2,611 | -4,127 |
| VOL-LAG | 52,150 | 28/25 | -2,485 | -1,220 | -3,405 |
| VOL-MAX | 49,425 | 17/24 | -5,034 | -4,713 | -6,079 |
| VOL-JOINT | 50,987 | 15/16 | -2,806 | -2,573 | -3,747 |
| ACTIVE-BODY | 51,653 | 11/9 | -1,327 | -2,443 | -3,113 |
| ACTIVE-COUNT | 49,991 | 15/19 | -4,339 | -5,010 | -5,750 |
| ACTIVE-LAG | 52,270 | 56/50 | -3,535 | -2,646 | -4,451 |

### BTC 2020–2021

LAST 57,362 ; COUNT 57,365 ; RANGE 58,793 ; BODY 59,335. Régime actif 331/731 ; activité retardée différente sur 345; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 137/145/155/151/163. 26/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 57,647 | 55/58 | -2,131 | -1,541 | -3,431 |
| VOL-INVERSE | 58,297 | 37/36 | -0,889 | -0,589 | -2,502 |
| VOL-ROT | 55,815 | 56/73 | -4,461 | -3,588 | -5,831 |
| VOL-LAG | 58,018 | 46/48 | -1,562 | -0,974 | -3,188 |
| VOL-MAX | 58,269 | 37/37 | -0,921 | -0,699 | -2,319 |
| VOL-JOINT | 58,554 | 23/18 | -0,094 | -0,177 | -2,088 |
| ACTIVE-BODY | 57,475 | 22/25 | -1,345 | -1,784 | -3,447 |
| ACTIVE-COUNT | 56,501 | 39/48 | -3,081 | -3,490 | -4,978 |
| ACTIVE-LAG | 57,165 | 120/112 | -3,947 | -2,730 | -4,885 |

### ETH 2019–2019

LAST 56,510 ; COUNT 52,652 ; RANGE 54,747 ; BODY 56,363. Régime actif 169/365 ; activité retardée différente sur 181; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 79/72/98/102/99. 28/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 54,708 | 38/44 | -5,191 | -0,638 | -4,365 |
| VOL-INVERSE | 53,218 | 35/47 | -6,947 | -2,798 | -6,011 |
| VOL-ROT | 55,755 | 50/53 | -4,938 | -0,812 | -3,568 |
| VOL-LAG | 53,708 | 44/54 | -7,995 | -2,257 | -7,004 |
| VOL-MAX | 52,288 | 26/41 | -8,076 | -3,906 | -8,033 |
| VOL-JOINT | 52,249 | 28/43 | -8,003 | -2,883 | -7,538 |
| ACTIVE-BODY | 52,611 | 31/45 | -7,756 | -2,639 | -6,631 |
| ACTIVE-COUNT | 51,945 | 33/49 | -8,514 | -3,068 | -7,584 |
| ACTIVE-LAG | 48,712 | 76/104 | -12,977 | -9,887 | -11,910 |

### ETH 2020–2021

LAST 55,271 ; COUNT 57,356 ; RANGE 56,031 ; BODY 57,164. Régime actif 341/731 ; activité retardée différente sur 353; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 142/163/165/169/176. 28/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 57,772 | 84/65 | 0,164 | -1,193 | -1,333 |
| VOL-INVERSE | 56,778 | 84/69 | -0,952 | -2,620 | -2,489 |
| VOL-ROT | 55,797 | 101/93 | -1,748 | -3,382 | -3,585 |
| VOL-LAG | 56,763 | 99/87 | -1,480 | -2,515 | -2,846 |
| VOL-MAX | 57,330 | 73/58 | -0,279 | -2,236 | -1,862 |
| VOL-JOINT | 57,302 | 72/57 | -0,552 | -2,045 | -1,587 |
| ACTIVE-BODY | 55,975 | 74/69 | -1,763 | -3,326 | -3,225 |
| ACTIVE-COUNT | 56,017 | 75/71 | -1,546 | -3,077 | -3,128 |
| ACTIVE-LAG | 50,974 | 170/199 | -8,104 | -9,750 | -9,342 |

### XRP 2019–2019

LAST 58,100 ; COUNT 56,267 ; RANGE 55,897 ; BODY 56,199. Régime actif 180/365 ; activité retardée différente sur 180; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 75/77/90/85/83. 26/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 58,944 | 43/40 | -3,346 | -0,701 | -0,073 |
| VOL-INVERSE | 58,348 | 39/37 | -3,850 | -1,161 | -0,515 |
| VOL-ROT | 58,839 | 43/41 | -3,880 | -2,006 | -1,665 |
| VOL-LAG | 57,941 | 41/40 | -3,958 | -1,078 | -0,950 |
| VOL-MAX | 55,249 | 21/28 | -5,451 | -3,664 | -3,896 |
| VOL-JOINT | 58,484 | 47/43 | -3,784 | -0,700 | -0,391 |
| ACTIVE-BODY | 55,256 | 35/43 | -6,286 | -3,150 | -3,381 |
| ACTIVE-COUNT | 56,109 | 25/31 | -4,789 | -2,439 | -2,493 |
| ACTIVE-LAG | 52,647 | 50/72 | -9,066 | -8,049 | -8,217 |

### XRP 2020–2021

LAST 56,684 ; COUNT 55,998 ; RANGE 54,861 ; BODY 54,731. Régime actif 353/731 ; activité retardée différente sur 352; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 142/144/136/140/155. 26/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 55,898 | 76/81 | -3,382 | -1,877 | -0,667 |
| VOL-INVERSE | 57,165 | 74/71 | -1,776 | -0,701 | 0,655 |
| VOL-ROT | 54,661 | 78/91 | -4,833 | -3,923 | -2,544 |
| VOL-LAG | 57,189 | 81/79 | -2,415 | -0,480 | 0,653 |
| VOL-MAX | 56,590 | 36/41 | -2,103 | -1,120 | 0,128 |
| VOL-JOINT | 55,949 | 76/85 | -3,369 | -1,417 | -0,402 |
| ACTIVE-BODY | 54,774 | 70/87 | -4,616 | -3,181 | -1,639 |
| ACTIVE-COUNT | 56,199 | 57/63 | -2,709 | -1,618 | -0,477 |
| ACTIVE-LAG | 55,051 | 131/136 | -5,774 | -4,102 | -2,614 |

### LTC 2019–2019

LAST 53,709 ; COUNT 54,557 ; RANGE 54,782 ; BODY 53,649. Régime actif 163/365 ; activité retardée différente sur 208; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 77/78/89/85/93. 27/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 54,444 | 34/31 | -2,823 | -2,509 | -2,989 |
| VOL-INVERSE | 54,805 | 28/24 | -3,041 | -3,198 | -2,773 |
| VOL-ROT | 56,892 | 31/19 | -0,530 | -0,716 | -0,498 |
| VOL-LAG | 53,131 | 26/28 | -3,738 | -4,347 | -3,333 |
| VOL-MAX | 53,288 | 19/20 | -2,293 | -3,430 | -3,301 |
| VOL-JOINT | 55,225 | 41/35 | -2,821 | -2,108 | -2,366 |
| ACTIVE-BODY | 50,083 | 48/62 | -7,075 | -7,760 | -6,078 |
| ACTIVE-COUNT | 51,659 | 63/71 | -6,390 | -6,031 | -6,555 |
| ACTIVE-LAG | 55,083 | 22/17 | -0,781 | -2,255 | -0,521 |

### LTC 2020–2021

LAST 53,245 ; COUNT 51,372 ; RANGE 53,970 ; BODY 52,936. Régime actif 351/731 ; activité retardée différente sur 363; VOL-RANK diffère des codes RANGE/BODY/INVERSE/ROT/LAG sur 139/154/171/154/187. 27/28 vecteurs de décisions distincts.

| Tête | BA | R/D | b95 vs LAST | b95 vs COUNT | b95 vs BODY |
|---|---:|---:|---:|---:|---:|
| VOL-RANK | 51,274 | 53/70 | -4,495 | -1,843 | -3,747 |
| VOL-INVERSE | 51,599 | 49/61 | -3,667 | -1,685 | -3,191 |
| VOL-ROT | 51,808 | 46/59 | -3,317 | -1,308 | -3,025 |
| VOL-LAG | 52,752 | 58/63 | -2,961 | -0,449 | -2,152 |
| VOL-MAX | 52,397 | 29/39 | -2,426 | -0,889 | -2,509 |
| VOL-JOINT | 51,925 | 61/75 | -3,649 | -0,712 | -2,805 |
| ACTIVE-BODY | 52,689 | 108/106 | -3,504 | -1,623 | -2,645 |
| ACTIVE-COUNT | 52,439 | 129/130 | -4,238 | -1,658 | -3,581 |
| ACTIVE-LAG | 54,368 | 37/30 | -0,801 | 0,923 | 0,290 |

## Conclusion

BTC récent : VOL-JOINT 58,554 % (23 réparations, 18 dégradations) contre LAST 57,362 %, borne −0,094 point ; contre COUNT −0,177, BODY −2,088. VOL-RANK 57,647 % est moins bon que son inversion 58,297 % et le retard 58,018 %. L'activité conditionnelle BODY 57,475 % est inférieure à BODY seul 59,335 %, quoique 331/731 jours soient actifs et 345 aient une activité différente après retard. Le code de rang relatif se distingue de BODY sur 145/731 dates, il ne s'agit pas d'une simple copie, mais 36 occurrences de codes VOL-RANK sont inédites au TRAIN. En 2019 VOL-RANK 49,092 % et VOL-JOINT 50,987 % ne confirment pas le résultat récent. ETH 2020–2021 : VOL-RANK seul atteint 57,772 %, b95 +0,164 face à LAST mais −1,193 face à COUNT ; l'unique borne positive contre LAST sur les 72 nouveaux scores n'est pas un gain robuste. XRP et LTC : les témoins inversion, rotation ou retard égalent ou dépassent la tête proposée selon période. Pas de transport, ni 60 %, ni promotion. Ne pas retoucher les seuils sur MONITOR. Prochaine piste : volume et activité à support suffisant avec mesure d'information réellement différente du simple classement des pairs, pas un nouveau balayage de ce rang.
