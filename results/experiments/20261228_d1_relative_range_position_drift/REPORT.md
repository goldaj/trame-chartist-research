# Dérive de position relative dans la bougie J+1

Protocole gelé `dbb4a7de2947dd5726f701392ca4d16da6fc6292`. 1 225 fixtures, invariance affine exacte ; 3 653 lignes historiques 2012–2021, empreinte FNV contrôlée, 48 évaluations sur six fenêtres DEV. Positions relatives comparées par produit croisé entier, fourchette nulle traitée à zéro (4 cas 2015, aucun ensuite). Réserve fermée.

| Bloc | Bras | BA | NLL | R/D vs LAST | Borne basse vs LAST |
|---|---|---:|---:|---:|---:|
| 2015 | LAST | 44,059 % | 0.69894 | 0/0 | 0,000 pp |
| 2015 | MIDSHIFT | 44,771 % | 0.70100 | 27/26 | -2,567 pp |
| 2015 | RELPOSDRIFT | 52,215 % | 0.69737 | 105/78 | 2,386 pp |
| 2015 | CURRENTLOC | 42,615 % | 0.70196 | 19/23 | -3,671 pp |
| 2015 | JOINT | 48,778 % | 0.69862 | 58/41 | -0,753 pp |
| 2015 | LOC2 | 43,889 % | 0.70097 | 52/55 | -5,091 pp |
| 2015 | LAGDRIFT | 45,471 % | 0.70372 | 94/89 | -4,384 pp |
| 2015 | OUTSIDE | 48,143 % | 0.69834 | 54/42 | -0,432 pp |
| 2016 | LAST | 46,932 % | 0.69317 | 0/0 | 0,000 pp |
| 2016 | MIDSHIFT | 49,176 % | 0.69521 | 88/72 | -2,734 pp |
| 2016 | RELPOSDRIFT | 49,542 % | 0.69489 | 88/94 | -2,227 pp |
| 2016 | CURRENTLOC | 52,720 % | 0.69269 | 150/143 | 0,286 pp |
| 2016 | JOINT | 49,542 % | 0.69639 | 88/94 | -2,227 pp |
| 2016 | LOC2 | 47,711 % | 0.69998 | 48/52 | -3,617 pp |
| 2016 | LAGDRIFT | 51,117 % | 0.69297 | 96/85 | -1,378 pp |
| 2016 | OUTSIDE | 45,247 % | 0.69825 | 67/81 | -6,567 pp |
| 2017 | LAST | 46,597 % | 0.69414 | 0/0 | 0,000 pp |
| 2017 | MIDSHIFT | 49,298 % | 0.69390 | 23/22 | 0,342 pp |
| 2017 | RELPOSDRIFT | 48,116 % | 0.69493 | 90/89 | -2,691 pp |
| 2017 | CURRENTLOC | 45,185 % | 0.69671 | 10/11 | -3,066 pp |
| 2017 | JOINT | 47,886 % | 0.69545 | 90/90 | -3,011 pp |
| 2017 | LOC2 | 45,904 % | 0.70127 | 33/43 | -3,646 pp |
| 2017 | LAGDRIFT | 47,023 % | 0.69494 | 34/48 | -2,182 pp |
| 2017 | OUTSIDE | 48,113 % | 0.69448 | 42/55 | -2,040 pp |
| 2018 | LAST | 44,368 % | 0.69359 | 0/0 | 0,000 pp |
| 2018 | MIDSHIFT | 52,095 % | 0.69365 | 143/115 | 3,041 pp |
| 2018 | RELPOSDRIFT | 49,677 % | 0.69199 | 103/82 | 0,696 pp |
| 2018 | CURRENTLOC | 51,991 % | 0.69337 | 113/83 | 2,548 pp |
| 2018 | JOINT | 47,231 % | 0.69316 | 70/59 | -0,780 pp |
| 2018 | LOC2 | 51,225 % | 0.69242 | 107/82 | 0,748 pp |
| 2018 | LAGDRIFT | 50,925 % | 0.69347 | 104/80 | 2,489 pp |
| 2018 | OUTSIDE | 50,562 % | 0.69335 | 108/85 | 1,889 pp |
| 2019 | LAST | 51,005 % | 0.69296 | 0/0 | 0,000 pp |
| 2019 | MIDSHIFT | 49,773 % | 0.69357 | 22/28 | -4,648 pp |
| 2019 | RELPOSDRIFT | 48,490 % | 0.69694 | 57/70 | -7,729 pp |
| 2019 | CURRENTLOC | 51,854 % | 0.69415 | 17/13 | -1,447 pp |
| 2019 | JOINT | 48,490 % | 0.69683 | 57/70 | -7,729 pp |
| 2019 | LOC2 | 50,902 % | 0.69352 | 72/75 | -6,303 pp |
| 2019 | LAGDRIFT | 49,364 % | 0.69328 | 48/51 | -5,522 pp |
| 2019 | OUTSIDE | 48,948 % | 0.69335 | 39/44 | -5,865 pp |
| 2020 | LAST | 57,362 % | 0.69144 | 0/0 | 0,000 pp |
| 2020 | MIDSHIFT | 56,103 % | 0.69175 | 46/65 | -3,608 pp |
| 2020 | RELPOSDRIFT | 52,151 % | 0.69190 | 100/161 | -8,295 pp |
| 2020 | CURRENTLOC | 57,025 % | 0.69057 | 61/67 | -2,720 pp |
| 2020 | JOINT | 50,477 % | 0.69235 | 156/219 | -10,993 pp |
| 2020 | LOC2 | 53,770 % | 0.69161 | 128/140 | -7,327 pp |
| 2020 | LAGDRIFT | 57,362 % | 0.69132 | 0/0 | 0,000 pp |
| 2020 | OUTSIDE | 53,695 % | 0.69118 | 81/126 | -6,549 pp |

RELPOSDRIFT 2015 52,215 % contre LAST 44,059 % (105R/78D, borne +2,386 pp), également borne positive contre MIDSHIFT et LOC2 sur ce lot. En 2018, MIDSHIFT 52,095 % contre anomalie LAST 44,368 %. Aucun gain transporté aux fenêtres 2019 et 2020/21 : RELPOSDRIFT 52,151 % récent contre LAST 57,362 %, 100R/161D, borne −8,295 pp. JOINT 50,477 %, LAGDRIFT exactement LAST, 397/731 états centre et dérive discordants. Les écarts de représentation ne donnent pas une direction fiable. Le choix préalable 38 jours change l'effectif TRAIN et l'orientation de LAST sur quelques cohortes proches de l'équilibre, ne pas comparer sans mêmes origines. TWIN gelé descriptif uniquement. Aucun 60 % confirmé ni réglage additionnel.

[Protocole](PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json). Aucun prix, poids, prévision individuelle publiés.
