# Récurrence des signes au même jour de semaine — BTC J+1

[Protocole gelé](PROTOCOL.md) avant calcul (commit beb1a2cd0cb6a69621a39e21f3c35dc7666ecca4). 60 évaluations, deux replays identiques, 16 fixtures, 116 contrôles de préfixe, 3620 origines avant 2022. FNV vérifié, aucune donnée de réserve lue. Code autonome `node run.js <CSV borné>` ; résultats agrégés uniquement. Aucune promotion.

## Balanced accuracy (%)

| Cibles | TRAIN | N | LAST | COUNT8 | CONTIG4 | P6 | P7 | P8 | RECENT7 | OLD7 | WORD7 | WORD7-REV |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 698 | 365 | 44,059 | 55,274 | 49,590 | 44,754 | 49,509 | 44,756 | 53,980 | 49,690 | 53,648 | 53,648 |
| 2016 | 1063 | 366 | 46,932 | 54,954 | 50,192 | 50,018 | 51,630 | 47,500 | 55,073 | 51,630 | 50,842 | 50,842 |
| 2017 | 1428 | 365 | 53,403 | 49,180 | 47,599 | 54,616 | 48,459 | 46,967 | 50,917 | 49,732 | 49,642 | 49,642 |
| 2018 | 1794 | 365 | 55,632 | 51,347 | 49,386 | 52,616 | 45,903 | 48,701 | 48,627 | 50,646 | 47,926 | 47,926 |
| 2019 | 2159 | 365 | 48,995 | 50,239 | 52,798 | 44,558 | 55,524 | 52,633 | 53,217 | 53,334 | 51,720 | 51,720 |
| 2020–21 | 2524 | 731 | 57,362 | 52,992 | 49,518 | 51,144 | 54,692 | 50,838 | 48,365 | 48,653 | 49,664 | 49,664 |

Les 4 lags de PERIOD7 remontent aux quatre précédentes clôtures du jour de semaine cible. Les contrôles artificiels P6 et P8 ont la même cardinalité. Le code est distinct : dans le lot récent, P7 diffère de P6 sur 528/731 origines, de P8 sur 534 et de CONTIG4 sur 523. WORD7 et WORD7-REV sont exactement la même information sous relabel bijectif, 6/6 vecteurs égaux ; ne pas compter comme deux signaux.

- 2019 P7 55,524 % vs LAST 48,995 (+6,529 pp, borne −1,126 pp ; 94 réparations/72 dégradations). Borne +4,645 pp vs P6, mais −0,215 vs COUNT8, −3,163 vs CONTIG4, −3,104 vs P8.
- 2020/21 P7 54,692 % vs LAST 57,362 (82 réparations/89 dégradations, borne −5,219 pp), malgré bornes +0,861 vs CONTIG4 et +0,172 vs P6 ; vs P8 −0,032 et COUNT8 −1,918. Le choix du jour peut apporter de l'information comparativement à des lags artificiels, mais pas un gain exploitable face au témoin simple.
- RECENT7 2015/16 atteint 53,980/55,073 ; récent 48,365. OLD7 et WORD7 récents <50 %. Pas de transport de la préférence de récence.
- La fenêtre commune commence i=32 plutôt que i=20 pour les lots précédents, soit 12 origines TRAIN anciennes retirées. LAST inverse son orientation en 2017 (53,403 ici contre 46,597 dans plusieurs lots précédents). Ce n'est pas une nouvelle performance de LAST ; c'est une fragilité du fit. Comparer les bras uniquement sur le support identique du protocole.

Aucune borne strictement positive vs tous les témoins prévus pour un bras nouveau, ni transport. Les scores sont exploratoires et ne comparent pas directement à TWIN gelé faute de ses prédictions appariées. Pas de conclusion financière. Réserve fermée.
