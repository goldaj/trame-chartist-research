# GRAM · L'âge des niveaux touchés ne suffit pas à prévoir le lendemain

[Protocole](PROTOCOL.md) et [code](check.js) gelés avant calcul, commit `3c85d42986784584628fa1b43f415632d0d3e368`. 48 évaluations/rejeux (12/12 parents exacts,36 autres fenêtres/bras dont18 témoins d'ordre) ; 945 géométries, 6 561 mots synthétiques, changements de code1 238/726/1 502, nombre de contacts et bougie terminale identiques après rotation, 116 préfixes et deux exécutions identiques (2,368/2,384 s), FNV64 agrégats `5aed48ec9cf8b261`.

| Pli | LAST | COUNT8 | RECENT | RECENT-ROT | RUN | RUN-ROT | EDGE | EDGE-ROT |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 (365) | 44,059 | 55,274 | 48,108 | 49,847 | 46,236 | 48,065 | 50,021 | 44,059 |
| 2016 (366) | 46,932 | 54,954 | 46,932 | 48,727 | 47,665 | 49,332 | 44,973 | 46,932 |
| 2017 (365) | 53,403 | 49,180 | 47,778 | 52,961 | 50,423 | 50,887 | 47,704 | 54,205 |
| 2018 (365) | 55,632 | 51,347 | 50,213 | 45,574 | 47,451 | 47,430 | 50,440 | 53,359 |
| 2019 (365) | 48,995 | 50,239 | 50,989 | 53,402 | 49,144 | 52,700 | 52,966 | 48,664 |
| 2020–2021 (731) | 57,362 | 52,992 | 54,258 | 51,797 | 52,613 | 51,976 | 51,988 | 49,968 |

Sur 2020–21, CONTACT-RECENT **54,258 %**, LAST57,362 %, COUNT8 52,992 %. Le témoin à niveaux permutés fait51,797 %, mais l'écart de +2,461 pp a une borne −1,536 pp ; 460 codes différents et343 décisions distinctes,177R166D vs témoin. Face à LAST,46R67D (17/36 non-hausse,29/31 hausse), borne−5,470 pp. Le support conjoint676/731 ne laisse qu'un plafond rétrospectif57,362 %. RUN : seulement77 codes différents du témoin, mais240 directions après ajustements distincts ; 52,613 vs51,976, b−2,492 pp et cap57,374. EDGE52,0 % vs49,968, b−1,584 contre rotation et −8,597 LAST.

2/18 bras réels ont une borne positive contre leur témoin d'ordre (EDGE2015, RECENT2018), sans preuve contre LAST/COUNT8. 2/36 positive LAST,0 COUNT8,0 conjoint,3 alias LAST ; zéro BA ou cap double≥60. Le nombre de changements de décisions peut dépasser le nombre de différences de code lorsque les modèles sont ajustés séparément ; les contacts sont des niveaux précédents comparés à un intervalle actuel, non séquence intrabougie. Aucune promotion, réserve fermée, pas de nouveau choix de seuil. [Agrégats](metrics.json), sans sortie unitaire.
