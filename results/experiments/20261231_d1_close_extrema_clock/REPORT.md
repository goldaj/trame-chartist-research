# J+1 — Horloge des extrêmes de clôture et de fourchette

[Protocole](PROTOCOL.md) gelé au commit `21a616a9a77fa15ffa4ea0883926b0b325ca5fad` avant les calculs. [Code](replay.js) · [Agrégats](metrics.json). 540/540 résultats parents identiques, 36 nouveaux scores, 576 évaluations/rejeux (3 nouveaux codes, 3 témoins, 6 fenêtres historiques). Deux exécutions indépendantes identiques 52.01 et 52.633s, FNV64 JSON `d0dec054e68c2c12`. 6561 fixtures, distinctions vraies/ROT 4917/5069/3205, invariances testées, 116 contrôles de préfixe. Aucun accès réserve.

| Période | Code | BA % | Borne absolue % | R/D vs LAST | Borne Δ LAST pp | Borne Δ COUNT pp | Borne Δ ROT pp | Support double | Plafond double % |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | EXTREMA-HIGH | 48,763 | 44,502 | 62/44 | 0,683 | -12,225 | -1,446 | 362/365 | 56,339 |
| 2015 | EXTREMA-HIGH-ROT | 46,534 | 42,472 | 32/24 | 0,068 | -14,257 | -6,084 | 345/365 | 55,958 |
| 2015 | EXTREMA-LOW | 52,903 | 49,926 | 114/80 | 3,811 | -6,986 | -1,587 | 339/365 | 57,818 |
| 2015 | EXTREMA-LOW-ROT | 49,887 | 46,322 | 67/49 | 2,020 | -10,555 | -7,583 | 338/365 | 58,203 |
| 2015 | EXTREMA-ORDER | 47,382 | 44,049 | 91/79 | -0,540 | -12,523 | -5,943 | 346/365 | 58,798 |
| 2015 | EXTREMA-ORDER-ROT | 50,454 | 46,021 | 72/51 | 2,153 | -10,127 | 0,249 | 365/365 | 59,913 |
| 2016 | EXTREMA-HIGH | 49,176 | 44,874 | 45/38 | -2,667 | -11,845 | -6,456 | 344/366 | 53,828 |
| 2016 | EXTREMA-HIGH-ROT | 51,172 | 46,618 | 63/49 | -0,667 | -9,599 | -2,268 | 313/366 | 54,103 |
| 2016 | EXTREMA-LOW | 51,355 | 47,155 | 82/61 | -0,469 | -7,790 | -0,645 | 355/366 | 56,758 |
| 2016 | EXTREMA-LOW-ROT | 45,925 | 42,466 | 39/55 | -3,968 | -14,027 | -10,723 | 338/366 | 55,385 |
| 2016 | EXTREMA-ORDER | 46,136 | 41,678 | 53/65 | -4,512 | -14,826 | -6,577 | 350/366 | 57,537 |
| 2016 | EXTREMA-ORDER-ROT | 48,608 | 44,574 | 29/32 | -0,827 | -10,624 | -2,253 | 347/366 | 56,758 |
| 2017 | EXTREMA-HIGH | 47,844 | 43,379 | 63/82 | -10,225 | -8,028 | -1,378 | 349/365 | 55,018 |
| 2017 | EXTREMA-HIGH-ROT | 46,893 | 43,288 | 61/79 | -10,197 | -7,608 | -3,447 | 357/365 | 55,356 |
| 2017 | EXTREMA-LOW | 52,405 | 47,418 | 77/79 | -6,045 | -4,119 | -5,916 | 359/365 | 56,951 |
| 2017 | EXTREMA-LOW-ROT | 53,339 | 48,753 | 87/98 | -5,950 | -1,557 | -4,281 | 346/365 | 55,676 |
| 2017 | EXTREMA-ORDER | 50,039 | 46,198 | 67/83 | -7,809 | -5,378 | -5,775 | 365/365 | 56,657 |
| 2017 | EXTREMA-ORDER-ROT | 51,068 | 47,497 | 64/76 | -6,553 | -3,062 | -3,699 | 349/365 | 54,940 |
| 2018 | EXTREMA-HIGH | 46,550 | 43,361 | 92/125 | -13,387 | -8,969 | -7,194 | 336/365 | 56,001 |
| 2018 | EXTREMA-HIGH-ROT | 49,944 | 47,195 | 78/99 | -10,485 | -4,855 | -0,598 | 353/365 | 56,027 |
| 2018 | EXTREMA-LOW | 50,919 | 47,502 | 58/76 | -7,722 | -3,872 | -5,802 | 346/365 | 55,758 |
| 2018 | EXTREMA-LOW-ROT | 53,023 | 49,000 | 51/60 | -6,450 | -2,080 | -1,399 | 324/365 | 56,249 |
| 2018 | EXTREMA-ORDER | 50,186 | 46,887 | 54/75 | -9,509 | -4,394 | -6,490 | 347/365 | 57,081 |
| 2018 | EXTREMA-ORDER-ROT | 50,087 | 44,647 | 69/89 | -12,275 | -6,763 | -5,988 | 365/365 | 57,751 |
| 2019 | EXTREMA-HIGH | 54,434 | 51,467 | 123/100 | -0,119 | 0,936 | -1,772 | 319/365 | 56,659 |
| 2019 | EXTREMA-HIGH-ROT | 51,803 | 47,357 | 80/70 | -2,171 | -4,386 | -7,785 | 302/365 | 51,620 |
| 2019 | EXTREMA-LOW | 58,153 | 53,851 | 99/65 | 3,711 | 2,609 | -3,492 | 334/365 | 59,068 |
| 2019 | EXTREMA-LOW-ROT | 56,721 | 52,656 | 127/100 | 0,979 | 1,796 | -6,598 | 353/365 | 58,052 |
| 2019 | EXTREMA-ORDER | 54,261 | 50,328 | 112/94 | -1,411 | -0,400 | 0,582 | 346/365 | 59,780 |
| 2019 | EXTREMA-ORDER-ROT | 46,383 | 41,385 | 64/75 | -7,584 | -9,744 | -14,808 | 365/365 | 59,019 |
| 2020–21 | EXTREMA-HIGH | 58,244 | 55,117 | 34/26 | -0,482 | 1,367 | 2,264 | 689/731 | 57,362 |
| 2020–21 | EXTREMA-HIGH-ROT | 52,412 | 49,978 | 136/151 | -8,413 | -3,505 | -9,314 | 731/731 | 58,339 |
| 2020–21 | EXTREMA-LOW | 51,916 | 48,905 | 157/182 | -9,619 | -5,058 | -5,472 | 717/731 | 58,453 |
| 2020–21 | EXTREMA-LOW-ROT | 53,645 | 51,013 | 121/150 | -7,739 | -2,806 | -1,859 | 663/731 | 57,502 |
| 2020–21 | EXTREMA-ORDER | 49,738 | 46,963 | 149/197 | -11,873 | -7,044 | -4,847 | 690/731 | 58,259 |
| 2020–21 | EXTREMA-ORDER-ROT | 51,194 | 48,530 | 158/211 | -10,281 | -5,382 | -2,008 | 731/731 | 58,728 |

## Lecture

- **2019 EXTREMA-LOW** : 58,153 % contre LAST 48,995 % et COUNT8 50,239 %. 99 corrections, 65 dégradations (classe0 42/35, classe1 57/30), bornes relatives +3,711 et +2,609 pp, mais rotation 56,721 % et borne contre rotation −3,492 pp. En 2020–21, LOW tombe à 51,916 % (157/182, dont classe0 34/128), sous les deux témoins. Le témoin rotatif lui-même avait des bornes positives contre LAST et COUNT en 2019.
- **2020–21 EXTREMA-HIGH** : 58,244 % contre LAST 57,362 %, COUNT8 52,992 % et rotation 52,412 %. 34 corrections/26 dégradations, classe0 9/14 et classe1 25/12. Borne relative −0,482 pp contre LAST, +1,367 pp contre COUNT et +2,264 pp contre ROT ; borne absolue 55,117 %. Support double 689/731 et plafond double 57,362 % : le résultat TRAIN-seul inclut des cellules que CAL ne soutient pas, le plafond double n'est donc pas celui de ce modèle. En 2019 HIGH 54,434 % et bornes −0,119/+0,936 pp contre les deux témoins ; pas de transfert statistique confirmé. Ne pas sélectionner après coup le haut contre le bas.
- Maximum 58,244 % (EXTREMA-HIGH, 2020), plafond double maximum 59,913 % (EXTREMA-ORDER-ROT, 2015, BA 50,454 %). 7/36 bornes positives vs LAST, 4/36 vs COUNT, 2/36 conjointes (2019 LOW et sa rotation), 0 alias exacts LAST ; zéro BA ou plafond double ≥60 %. Les résultats ne prouvent pas de signal robuste ni de propriété des extrêmes intrajournaliers. Pas de promotion, pas de réajustement sur ces dates. CUT/TWIN gelés uniquement contexte, pas appariés.
