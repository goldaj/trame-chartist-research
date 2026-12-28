# GRAM J+1 — Monotonie de suites achevées : frontière rare, mémoire non transportable

[Protocole](PROTOCOL.md) · [Code](check.js) · [Métriques](METRICS.json). Deux replays identiques sur le CSV Bitstamp 2012–21 épinglé, aucun accès réserve. 4 096 mots et 49 152 préfixes : 964 événements inc/déc (482 chacun), 1 180 mots au dernier type distinct après inversion de l'ordre. Le complément des signes ne change aucune frontière. Trois longueurs ne sont disponibles qu'après le début de la quatrième suite, donc jamais de clôture rétroactive. 54 évaluations (9 bras × 6 fenêtres) ; le rejeu de contrôle ne double pas le compte.

| Fenêtre | Origines | Événements (croissant/décroissant) | ALL3 | Mémoire ≤8 j |
|---|---:|---:|---:|---:|
| 2015 | 365 | 17 (10/7) | 204 | 128 |
| 2016 | 366 | 14 (9/5) | 190 | 112 |
| 2017 | 365 | 10 (5/5) | 164 | 81 |
| 2018 | 365 | 18 (11/7) | 203 | 132 |
| 2019 | 365 | 13 (6/7) | 187 | 101 |
| 2020–21 | 731 | 28 (13/15) | 415 | 229 |

| Fenêtre | Bras | BA % | NLL | Réparations/nuisances vs LAST | Borne inf. Δ vs LAST (pp) | Borne inf. Δ vs COUNT8 (pp) |
|---|---|---:|---:|---:|---:|---:|
| 2015 | LAST | 44,059 | 0.69894 | 0/0 | 0,000 | -18,458 |
| 2015 | COUNT8 | 56,571 | 0.68521 | 146/102 | 6,250 | 0,000 |
| 2015 | RUNAGE | 46,730 | 0.70304 | 60/53 | -1,671 | -15,051 |
| 2015 | ALL3 | 45,450 | 0.70130 | 52/50 | -2,735 | -16,017 |
| 2015 | EVENT | 43,560 | 0.70499 | 2/4 | -1,604 | -19,257 |
| 2015 | LASTTYPE | 44,059 | 0.70303 | 0/0 | 0,000 | -18,458 |
| 2015 | LASTAGE | 44,924 | 0.70267 | 25/21 | -2,254 | -17,583 |
| 2015 | JOINT | 48,200 | 0.70921 | 64/47 | 1,243 | -14,218 |
| 2015 | LAGTYPE | 44,059 | 0.70439 | 0/0 | 0,000 | -18,458 |
| 2016 | LAST | 46,932 | 0.69317 | 0/0 | 0,000 | -13,657 |
| 2016 | COUNT8 | 55,256 | 0.68784 | 126/99 | 3,050 | 0,000 |
| 2016 | RUNAGE | 48,672 | 0.69570 | 86/105 | -3,213 | -10,345 |
| 2016 | ALL3 | 46,099 | 0.69453 | 74/82 | -6,231 | -15,714 |
| 2016 | EVENT | 48,416 | 0.69432 | 96/69 | -2,335 | -11,190 |
| 2016 | LASTTYPE | 52,344 | 0.68999 | 51/21 | 2,592 | -8,277 |
| 2016 | LASTAGE | 46,850 | 0.69742 | 108/99 | -5,154 | -12,766 |
| 2016 | JOINT | 49,817 | 0.69503 | 72/63 | -1,393 | -11,171 |
| 2016 | LAGTYPE | 51,868 | 0.69079 | 49/21 | 2,146 | -8,565 |
| 2017 | LAST | 46,597 | 0.69414 | 0/0 | 0,000 | -7,250 |
| 2017 | COUNT8 | 49,180 | 0.70644 | 86/65 | -2,744 | 0,000 |
| 2017 | RUNAGE | 45,782 | 0.69569 | 46/50 | -5,107 | -8,991 |
| 2017 | ALL3 | 46,597 | 0.69413 | 0/0 | 0,000 | -7,250 |
| 2017 | EVENT | 46,028 | 0.69807 | 1/3 | -1,536 | -7,729 |
| 2017 | LASTTYPE | 54,096 | 0.68923 | 130/83 | 1,757 | -1,183 |
| 2017 | LASTAGE | 50,598 | 0.69321 | 134/84 | 0,163 | -3,296 |
| 2017 | JOINT | 53,821 | 0.68875 | 151/101 | 1,356 | -1,225 |
| 2017 | LAGTYPE | 52,455 | 0.69032 | 160/108 | 0,353 | -2,698 |
| 2018 | LAST | 44,368 | 0.69359 | 0/0 | 0,000 | -10,919 |
| 2018 | COUNT8 | 50,620 | 0.69797 | 138/114 | 1,764 | 0,000 |
| 2018 | RUNAGE | 51,694 | 0.69446 | 110/84 | 3,091 | -3,588 |
| 2018 | ALL3 | 51,341 | 0.69367 | 102/77 | 2,814 | -3,491 |
| 2018 | EVENT | 42,682 | 0.69387 | 5/11 | -4,249 | -12,449 |
| 2018 | LASTTYPE | 49,913 | 0.69662 | 101/81 | 1,336 | -4,430 |
| 2018 | LASTAGE | 50,460 | 0.69003 | 103/83 | 2,397 | -3,426 |
| 2018 | JOINT | 49,755 | 0.69529 | 100/80 | 0,897 | -4,558 |
| 2018 | LAGTYPE | 51,009 | 0.69562 | 103/79 | 2,609 | -3,400 |
| 2019 | LAST | 51,005 | 0.69296 | 0/0 | 0,000 | -2,720 |
| 2019 | COUNT8 | 50,506 | 0.69836 | 50/52 | -4,470 | 0,000 |
| 2019 | RUNAGE | 48,048 | 0.69290 | 75/85 | -7,536 | -6,456 |
| 2019 | ALL3 | 48,317 | 0.69372 | 43/50 | -6,074 | -5,601 |
| 2019 | EVENT | 50,972 | 0.69303 | 5/5 | -1,060 | -3,007 |
| 2019 | LASTTYPE | 53,832 | 0.68951 | 105/94 | -4,427 | -3,342 |
| 2019 | LASTAGE | 52,756 | 0.69414 | 93/83 | -3,620 | -1,651 |
| 2019 | JOINT | 54,281 | 0.68968 | 96/83 | -3,366 | -2,072 |
| 2019 | LAGTYPE | 54,098 | 0.68952 | 104/92 | -4,018 | -2,716 |
| 2020–21 | LAST | 57,362 | 0.69144 | 0/0 | 0,000 | 1,258 |
| 2020–21 | COUNT8 | 53,069 | 0.69571 | 97/130 | -7,653 | 0,000 |
| 2020–21 | RUNAGE | 57,601 | 0.69111 | 27/21 | -1,151 | 1,976 |
| 2020–21 | ALL3 | 57,362 | 0.69160 | 0/0 | 0,000 | 1,258 |
| 2020–21 | EVENT | 57,512 | 0.69107 | 8/7 | -0,837 | 1,350 |
| 2020–21 | LASTTYPE | 50,578 | 0.69472 | 153/207 | -10,580 | -6,319 |
| 2020–21 | LASTAGE | 50,457 | 0.69411 | 151/180 | -9,945 | -5,371 |
| 2020–21 | JOINT | 52,662 | 0.69689 | 135/173 | -8,134 | -3,635 |
| 2020–21 | LAGTYPE | 51,405 | 0.69389 | 157/205 | -9,715 | -5,490 |

Le signal mémorisé LASTTYPE bat LAST en 2016 (52,344 %, borne +2,592 pp) et 2017 (54,096 %, borne +1,757 pp), mais perd vs COUNT8 aux bornes −8,277 et −1,183 pp. En 2016 les décisions LASTTYPE et LAGTYPE sont proches sans borne positive incrémentale. En 2020/21, seulement 28 frontières sur 731 jours (415 inversions éligibles), mémoire récente 229 jours. LASTTYPE 50,578 % vs LAST 57,362 %, 153 réparations/207 nuisances, borne −10,580 pp. JOINT 52,662 % et EVENT 57,512 % (8R/7H, borne −0,837 pp). RUNAGE seul 57,601 % avec borne −1,151 pp ; ne pas promouvoir. Une grande partie de la mémoire LASTTYPE subsiste au-delà de huit jours ; la périodicité passée ne suffit pas à prévoir le signe suivant. Aucun candidat n'atteint les exigences préenregistrées. Pas de retuning. TWIN gelé 56,317 % descriptif seulement ; aucun 60 % confirmé, aucune rentabilité déduite.
