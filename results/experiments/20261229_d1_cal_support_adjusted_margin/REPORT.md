# Marge corrigée du soutien TRAIN J+1

[Préenregistrement](PROTOCOL.md) `3352659623fd28fca7337280b0dcc797d6cf03f9`. 438 scores (54 têtes, 384 routes) et 48 plafonds diagnostiques. 54/54 statistiques des couples et 96/96 BA des routes GLOBAL/RAW reproduites exactement du parent cal_relative_rank_margin ; 8 297 fixtures, 116 préfixes des features, hash source et deux replays exacts (8540/8532 ms). Six fenêtres chronologiques. Approximation V de variance de log-rapport des probabilités par classe, division par sqrt(V) ; ce n'est pas un intervalle de confiance valide pour données autocorrélées. Seuls comptes TRAIN ; portes apprises avec labels CAL, témoins directs sans CAL. Bootstrap 1000 blocs30, toutes origines DEV conservées.

## Résultats

| Donneur 2020–21 | GLOBAL | RAW | Z | SUPPORT | LAG | INVERSE | Z-ONLY | RAW-ONLY | Z borne vs LAST (pp) | Z R/D |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| COUNT8 | 57.362 | 57.362 | 53.069 | 57.362 | 54.322 | 57.362 | 53.069 | 52.992 | -7.757 | 97/130 |
| LAG7 | 48.279 | 48.279 | 53.885 | 48.279 | 48.279 | 51.757 | 51.757 | 48.279 | -5.831 | 58/97 |
| CLOSELOC | 57.132 | 57.132 | 57.132 | 57.132 | 56.556 | 57.362 | 57.362 | 57.132 | -1.507 | 17/20 |
| BODY | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 0.000 | 0/0 |
| GAP | 57.362 | 57.362 | 57.362 | 57.362 | 57.288 | 55.035 | 57.362 | 57.362 | 0.000 | 0/0 |
| WICK | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 57.488 | 0.000 | 0/0 |
| ACTIVITY | 57.362 | 57.362 | 57.362 | 57.362 | 57.362 | 51.328 | 51.328 | 51.328 | 0.000 | 0/0 |
| RANGE | 49.370 | 53.278 | 53.278 | 49.370 | 51.301 | 53.454 | 53.454 | 53.454 | -6.660 | 64/109 |

LAST = 57,362 %. Sur 6 704 désaccords des couples-fenêtres, Z diffère RAW sur 1 356, LAG sur1 928, SUPPORT sur3 682 ; zéro égalité. Z change 520 décisions vs RAW. COUNT8 : cinq états récents sur232 diffèrent de RAW, pourtant la porte CAL bascule 227 désaccords vers le donneur et BA53,069 (97 R/130 D, borne −7,757 contre LAST), alors que RAW=LAST. Le modèle direct Z-ONLY est ici exactement Z, sans gain. Une différence minime de classement peut donc changer le verdict CAL d'une cellule entière. LAG7 récent Z53,885 contre RAW et SUPPORT48,279, borne +2,792 vs ces deux mauvais contrôles, mais −5,831 vs LAST, 58 R/97 D. Le simple état de confiance ajustée ne suffit pas à valider un donneur. CLOSELOC : les 37 états récents changent tous entre Z et RAW, mais exactement mêmes décisions ; Z-ONLY revient à LAST. RANGE Z exact RAW, 53,278 ; SUPPORT49,370. Cinq Z anciens ont borne positive contre LAST, aucun simultanément contre LAST, donneur, GLOBAL, RAW, SUPPORT et LAG. Il n'y a pas d'amélioration transportable. Ne pas modifier le prior, le seuil minimal ou la formule sur ces mêmes DEV. Réserve fermée ; [code](run.js), [agrégats](metrics.json), aucune donnée brute republiée.
