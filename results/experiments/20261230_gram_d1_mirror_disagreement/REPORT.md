# GRAM J1 — Les paires miroir ne distinguent pas les bonnes corrections

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Gel préalable `b0f83bb52ddbdc6d695c6210b2e639bad0ace06c`. 324/324 BA parent identiques ; 36 nouveaux scores, 360 scores/rejeux. 6 561 mots synthétiques, changements de codes sous permutation 3 240/3 240/1 944, 116 préfixes inchangés. Deux exécutions identiques (40,984 s et 40,069 s), FNV-1a JSON compact `fa92fe13807acd18`.

| Fenêtre | Bras | BA % | Borne absolue % | R/D vs LAST | Borne vs LAST (pp) | Borne vs COUNT8 (pp) | Plafond double support % |
|---|---|---:|---:|---:|---:|---:|---:|
| 2015 | MIRROR-NONZERO-SAME | 47,996 | 43,686 | 45/32 | 0,964 | -13,491 | 56,605 |
| 2015 | MIRROR-NONZERO-SAME-PERM | 44,804 | 40,959 | 44/43 | -1,889 | -15,646 | 56,622 |
| 2015 | MIRROR-NONZERO-OPP | 48,978 | 42,346 | 59/41 | -0,864 | -14,046 | 54,745 |
| 2015 | MIRROR-NONZERO-OPP-PERM | 46,135 | 42,818 | 63/56 | -1,713 | -14,167 | 55,243 |
| 2015 | MIRROR-SILENCE | 48,975 | 45,203 | 110/94 | -2,148 | -12,078 | 58,601 |
| 2015 | MIRROR-SILENCE-PERM | 43,691 | 40,976 | 50/53 | -4,262 | -16,342 | 56,954 |
| 2016 | MIRROR-NONZERO-SAME | 51,429 | 47,195 | 43/39 | 0,370 | -7,615 | 55,137 |
| 2016 | MIRROR-NONZERO-SAME-PERM | 50,897 | 46,837 | 95/78 | -2,363 | -8,394 | 54,093 |
| 2016 | MIRROR-NONZERO-OPP | 50,284 | 45,899 | 62/50 | -2,656 | -8,523 | 55,137 |
| 2016 | MIRROR-NONZERO-OPP-PERM | 53,324 | 49,982 | 70/48 | 1,281 | -6,386 | 56,639 |
| 2016 | MIRROR-SILENCE | 55,009 | 52,419 | 109/91 | 2,739 | -4,181 | 58,077 |
| 2016 | MIRROR-SILENCE-PERM | 54,286 | 51,102 | 65/49 | 2,896 | -5,987 | 58,214 |
| 2017 | MIRROR-NONZERO-SAME | 51,252 | 47,886 | 65/79 | -6,425 | -3,403 | 53,403 |
| 2017 | MIRROR-NONZERO-SAME-PERM | 55,553 | 51,974 | 81/74 | -2,046 | 0,186 | 55,815 |
| 2017 | MIRROR-NONZERO-OPP | 53,694 | 49,795 | 50/52 | -2,853 | -1,316 | 55,152 |
| 2017 | MIRROR-NONZERO-OPP-PERM | 48,811 | 44,992 | 56/75 | -8,457 | -5,725 | 54,341 |
| 2017 | MIRROR-SILENCE | 49,729 | 45,363 | 83/112 | -8,027 | -6,193 | 55,830 |
| 2017 | MIRROR-SILENCE-PERM | 50,729 | 46,257 | 85/105 | -7,914 | -4,889 | 53,774 |
| 2018 | MIRROR-NONZERO-SAME | 51,400 | 46,929 | 89/104 | -10,578 | -5,150 | 55,632 |
| 2018 | MIRROR-NONZERO-SAME-PERM | 53,781 | 49,059 | 68/75 | -7,317 | -2,940 | 55,632 |
| 2018 | MIRROR-NONZERO-OPP | 51,931 | 47,808 | 94/108 | -9,828 | -5,187 | 55,717 |
| 2018 | MIRROR-NONZERO-OPP-PERM | 49,923 | 45,312 | 83/104 | -12,307 | -7,251 | 55,632 |
| 2018 | MIRROR-SILENCE | 52,512 | 49,579 | 67/77 | -6,877 | -2,680 | 57,682 |
| 2018 | MIRROR-SILENCE-PERM | 48,485 | 45,196 | 82/108 | -12,318 | -7,057 | 55,695 |
| 2019 | MIRROR-NONZERO-SAME | 46,735 | 42,630 | 76/84 | -6,859 | -8,986 | 55,240 |
| 2019 | MIRROR-NONZERO-SAME-PERM | 56,076 | 51,809 | 106/79 | 2,296 | 0,261 | 58,422 |
| 2019 | MIRROR-NONZERO-OPP | 53,333 | 49,054 | 66/50 | -0,645 | -2,576 | 54,158 |
| 2019 | MIRROR-NONZERO-OPP-PERM | 47,563 | 43,517 | 44/51 | -5,475 | -7,790 | 54,028 |
| 2019 | MIRROR-SILENCE | 50,739 | 46,218 | 92/86 | -5,376 | -4,588 | 57,417 |
| 2019 | MIRROR-SILENCE-PERM | 50,457 | 45,308 | 101/96 | -6,729 | -5,722 | 53,333 |
| 2020–21 | MIRROR-NONZERO-SAME | 52,300 | 49,786 | 191/227 | -9,549 | -4,354 | 57,362 |
| 2020–21 | MIRROR-NONZERO-SAME-PERM | 49,741 | 47,445 | 143/190 | -10,975 | -6,282 | 57,362 |
| 2020–21 | MIRROR-NONZERO-OPP | 47,424 | 44,873 | 220/287 | -14,740 | -9,433 | 57,843 |
| 2020–21 | MIRROR-NONZERO-OPP-PERM | 51,968 | 49,097 | 122/138 | -7,940 | -3,670 | 57,506 |
| 2020–21 | MIRROR-SILENCE | 52,649 | 49,465 | 108/142 | -8,130 | -3,578 | 57,362 |
| 2020–21 | MIRROR-SILENCE-PERM | 50,924 | 48,538 | 127/164 | -9,669 | -4,847 | 57,554 |

Sur 731 jours récents, LAST 57,362 %, COUNT8 52,992 %. **SAME 52,300 %, 191R/227D (classe0 81R/103D, classe1 110R/124D)**, borne −9,549 points LAST, −4,354 COUNT8 et −0,819 contre la permutation (49,741 %). Le nombre de paires opposées détériore davantage : OPP 47,424 %, 220R/287D, contre 51,968 % permuté. SILENCE 52,649 %, 108R/142D, témoin 50,924 %, borne −1,075 contre ce témoin. Les trois vrais bras n'ont aucun gain confirmé contre le repère ni leur contrôle propre sur cette fenêtre. Support double 724/726/703 jours, cap OPP 57,843 %. Les motifs sont réellement différents (fixtures), pas des alias, mais cela ne garantit pas des corrections utiles.

Le maximum de BA est 56,076 % (MIRROR-NONZERO-SAME-PERM, 2019), borne positive contre LAST et COUNT8 sur ce témoin ancien seulement, non transportée. Plafond double max 58,601 % (MIRROR-SILENCE, 2015, réel 48,975 %). 6/36 bornes positives LAST, 2/36 COUNT8, 1/36 les deux, 0/36 alias LAST. Aucune BA ou plafond double à 60 %. Ne pas sélectionner après coup le témoin permuté ni renverser les mauvais bras. TWIN gelé 56,317% à titre descriptif, non apparié. Réserve fermée.
