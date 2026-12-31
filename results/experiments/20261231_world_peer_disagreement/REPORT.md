# WORLD — Désaccord entre pairs derrière la médiane

[Protocole](PROTOCOL.md) fixé au commit `a302fdfb2dd4192f6b62b98d8c4eabdb84b8c720` avant calcul. [Code](replay.py) · [Agrégats](metrics.json). 568/568 agrégats parents complets exacts, 48 nouveaux scores, 616 évaluations/rejeux (3 nouveaux codes, 3 contrôles, 8 fenêtres). 16 SHA, 188 préfixes, 6561 fixtures, distinctions brutes 0/5474/3456, deux reprises identiques (24,803/23,818s), SHA-256 JSON complet `ac5f4443b335de7ba3cb660b62befc8db8713858e95c61156d9ce5750335db67`. Agrégats publics : BA parents et métriques complètes nouveaux bras. Aucun accès réserve.

| Actif | Période | Code | BA % | Borne absolue % | R/D vs LAST | Borne Δ LAST pp | Borne Δ COUNT pp | Borne Δ ROT pp | Support | Plafond supporté % |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | PEER-MEAN-CONFLICT | 48,263 | 44,895 | 22/32 | -5,977 | -7,361 | 0,000 | 365/365 | 52,143 |
| BTC | 2019 | PEER-MEAN-CONFLICT-ROT | 48,263 | 44,895 | 22/32 | -5,977 | -7,361 | 0,000 | 365/365 | 52,143 |
| BTC | 2019 | PEER-SKEW-ALIGN | 53,681 | 48,314 | 35/25 | -1,306 | -2,799 | 0,092 | 210/365 | 56,173 |
| BTC | 2019 | PEER-SKEW-ALIGN-ROT | 48,993 | 44,985 | 7/15 | -4,078 | -5,941 | -9,829 | 202/365 | 55,409 |
| BTC | 2019 | PEER-OUTSIDE | 51,005 | 46,501 | 0/0 | 0,000 | -3,619 | -1,299 | 275/365 | 54,401 |
| BTC | 2019 | PEER-OUTSIDE-ROT | 50,658 | 45,487 | 21/21 | -2,521 | -4,816 | -2,521 | 255/365 | 54,128 |
| BTC | 2020–21 | PEER-MEAN-CONFLICT | 53,807 | 50,824 | 31/55 | -6,464 | -6,656 | 0,000 | 731/731 | 57,362 |
| BTC | 2020–21 | PEER-MEAN-CONFLICT-ROT | 53,807 | 50,824 | 31/55 | -6,464 | -6,656 | 0,000 | 731/731 | 57,362 |
| BTC | 2020–21 | PEER-SKEW-ALIGN | 56,271 | 52,923 | 90/94 | -4,474 | -4,486 | -2,397 | 490/731 | 57,393 |
| BTC | 2020–21 | PEER-SKEW-ALIGN-ROT | 55,545 | 52,242 | 13/30 | -3,000 | -4,113 | -4,084 | 438/731 | 57,362 |
| BTC | 2020–21 | PEER-OUTSIDE | 57,362 | 53,972 | 0/0 | 0,000 | -2,303 | 0,370 | 546/731 | 57,362 |
| BTC | 2020–21 | PEER-OUTSIDE-ROT | 54,411 | 51,228 | 53/64 | -5,491 | -6,075 | -5,491 | 583/731 | 57,362 |
| ETH | 2019 | PEER-MEAN-CONFLICT | 53,335 | 49,303 | 37/49 | -8,544 | -3,881 | 0,000 | 320/365 | 56,714 |
| ETH | 2019 | PEER-MEAN-CONFLICT-ROT | 53,335 | 49,303 | 37/49 | -8,544 | -3,881 | 0,000 | 320/365 | 56,714 |
| ETH | 2019 | PEER-SKEW-ALIGN | 53,522 | 50,224 | 21/32 | -5,263 | -2,805 | 1,118 | 325/365 | 57,137 |
| ETH | 2019 | PEER-SKEW-ALIGN-ROT | 49,388 | 45,610 | 37/62 | -10,037 | -7,310 | -6,763 | 351/365 | 57,843 |
| ETH | 2019 | PEER-OUTSIDE | 53,719 | 50,030 | 23/32 | -6,071 | -4,009 | -6,071 | 295/365 | 56,892 |
| ETH | 2019 | PEER-OUTSIDE-ROT | 56,510 | 52,893 | 0/0 | 0,000 | 0,528 | -0,298 | 329/365 | 56,835 |
| ETH | 2020–21 | PEER-MEAN-CONFLICT | 52,576 | 50,170 | 67/86 | -5,071 | -7,706 | 0,000 | 628/731 | 55,271 |
| ETH | 2020–21 | PEER-MEAN-CONFLICT-ROT | 52,576 | 50,170 | 67/86 | -5,071 | -7,706 | 0,000 | 628/731 | 55,271 |
| ETH | 2020–21 | PEER-SKEW-ALIGN | 52,217 | 49,255 | 67/88 | -5,766 | -7,889 | -1,173 | 661/731 | 55,271 |
| ETH | 2020–21 | PEER-SKEW-ALIGN-ROT | 50,047 | 47,173 | 98/142 | -8,559 | -10,696 | -5,354 | 668/731 | 55,422 |
| ETH | 2020–21 | PEER-OUTSIDE | 51,734 | 48,742 | 68/92 | -6,388 | -8,714 | -6,388 | 575/731 | 55,476 |
| ETH | 2020–21 | PEER-OUTSIDE-ROT | 55,271 | 52,822 | 0/0 | 0,000 | -4,131 | 0,887 | 655/731 | 55,271 |
| XRP | 2019 | PEER-MEAN-CONFLICT | 58,100 | 54,790 | 0/0 | 0,000 | -1,278 | 0,000 | 291/365 | 58,100 |
| XRP | 2019 | PEER-MEAN-CONFLICT-ROT | 58,100 | 54,790 | 0/0 | 0,000 | -1,278 | 0,000 | 291/365 | 58,100 |
| XRP | 2019 | PEER-SKEW-ALIGN | 56,109 | 52,878 | 66/72 | -6,012 | -4,341 | -2,490 | 252/365 | 58,100 |
| XRP | 2019 | PEER-SKEW-ALIGN-ROT | 55,777 | 52,326 | 20/32 | -5,625 | -5,087 | -3,196 | 254/365 | 58,100 |
| XRP | 2019 | PEER-OUTSIDE | 53,567 | 49,877 | 11/25 | -7,337 | -7,087 | -5,480 | 264/365 | 58,100 |
| XRP | 2019 | PEER-OUTSIDE-ROT | 56,184 | 52,891 | 24/35 | -4,564 | -4,381 | -0,318 | 282/365 | 58,100 |
| XRP | 2020–21 | PEER-MEAN-CONFLICT | 56,684 | 53,555 | 0/0 | 0,000 | -1,261 | 0,000 | 570/731 | 56,684 |
| XRP | 2020–21 | PEER-MEAN-CONFLICT-ROT | 56,684 | 53,555 | 0/0 | 0,000 | -1,261 | 0,000 | 570/731 | 56,684 |
| XRP | 2020–21 | PEER-SKEW-ALIGN | 52,659 | 50,055 | 68/98 | -6,686 | -6,180 | -4,017 | 399/731 | 56,684 |
| XRP | 2020–21 | PEER-SKEW-ALIGN-ROT | 54,055 | 51,126 | 39/53 | -4,676 | -4,484 | -1,077 | 464/731 | 56,684 |
| XRP | 2020–21 | PEER-OUTSIDE | 57,596 | 54,207 | 34/31 | -0,573 | -0,709 | 0,759 | 482/731 | 57,596 |
| XRP | 2020–21 | PEER-OUTSIDE-ROT | 54,403 | 51,833 | 54/64 | -4,579 | -4,127 | -5,651 | 556/731 | 56,684 |
| LTC | 2019 | PEER-MEAN-CONFLICT | 53,709 | 50,436 | 0/0 | 0,000 | -3,429 | 0,000 | 327/365 | 54,137 |
| LTC | 2019 | PEER-MEAN-CONFLICT-ROT | 53,709 | 50,436 | 0/0 | 0,000 | -3,429 | 0,000 | 327/365 | 54,137 |
| LTC | 2019 | PEER-SKEW-ALIGN | 51,269 | 47,393 | 29/37 | -5,744 | -7,135 | 2,534 | 299/365 | 54,324 |
| LTC | 2019 | PEER-SKEW-ALIGN-ROT | 44,407 | 41,250 | 67/101 | -13,600 | -13,536 | -11,876 | 268/365 | 54,422 |
| LTC | 2019 | PEER-OUTSIDE | 52,583 | 48,654 | 39/42 | -3,999 | -5,201 | -9,729 | 291/365 | 55,541 |
| LTC | 2019 | PEER-OUTSIDE-ROT | 56,547 | 52,388 | 92/82 | -2,243 | -2,772 | -1,999 | 263/365 | 56,547 |
| LTC | 2020–21 | PEER-MEAN-CONFLICT | 53,245 | 50,347 | 0/0 | 0,000 | -0,458 | 0,000 | 649/731 | 53,690 |
| LTC | 2020–21 | PEER-MEAN-CONFLICT-ROT | 53,245 | 50,347 | 0/0 | 0,000 | -0,458 | 0,000 | 649/731 | 53,690 |
| LTC | 2020–21 | PEER-SKEW-ALIGN | 51,939 | 49,749 | 75/94 | -3,594 | -2,256 | 0,189 | 578/731 | 53,755 |
| LTC | 2020–21 | PEER-SKEW-ALIGN-ROT | 48,759 | 45,716 | 136/166 | -8,197 | -6,699 | -6,405 | 469/731 | 54,342 |
| LTC | 2020–21 | PEER-OUTSIDE | 51,104 | 47,816 | 46/68 | -3,796 | -3,353 | -4,039 | 602/731 | 53,245 |
| LTC | 2020–21 | PEER-OUTSIDE-ROT | 50,959 | 48,073 | 166/177 | -6,646 | -4,376 | -4,425 | 544/731 | 53,885 |

## Lecture

- MEAN-CONFLICT est exactement identique à sa rotation comme prévu avant calcul : sommer les votes des pairs dans une fenêtre rend l'ordre indifférent. BTC 48,263→53,807 % contre LAST 51,005→57,362. Ce témoin ne permet pas une inférence de temporalité ; il constitue un duplicata dont les résultats restent publiés, pas un modèle distinct.
- SKEW-ALIGN BTC 53,681 % en 2019 contre LAST 51,005, COUNT 51,651 et ROT 48,993. Borne contre ROT +0,092 pp, mais −1,306 et −2,799 contre les témoins locaux ; 35R25D. En 2020–21 56,271 % contre LAST57,362 et COUNT57,365, 90R94D, bornes −4,474/−4,486/−2,397 pp. Le signal ne se transporte pas.
- OUTSIDE BTC exactement LAST sur 1096 origines, seul avantage contre ROT récent provient de la dégradation du témoin. XRP OUTSIDE 57,596 % récent contre LAST56,684, COUNT55,998 et ROT54,403 ; bornes −0,573/−0,709/+0,759 pp, 34R31D. Pas de confirmation contre les deux témoins.
- Maximum 58,100 % (XRP 2019 PEER-MEAN-CONFLICT-ROT, alias LAST), plafond supporté maximal 58,100 %. 12/48 alias LAST, 0/48 borne positive LAST, 1/48 COUNT (alias ETH2019), zéro conjoint, zéro BA ou plafond supporté ≥60 %. Conserver la distinction entre dispersion des pairs et information directionnelle ; pas de promotion ni retuning sur ces dates.
