# Mémoire de récurrence des mots J+1

Protocole avant fit d9547375ce6268eabef93be8ca441b9edb3a3ebb. 7168 préfixes synthétiques : calcul avant mise à jour, parité avec recherche scalaire, extension sans révision. Deux replays identiques et 42 ajustements exploratoires. Amorçage commun t68 à cause du témoin historique 64 ; ne pas assimiler LAST ancien aux pilotes avec t7/t8 (orientation fragile 2016 et 2018).

| Fenêtre | N | LAST | WORD4 | AGE | DISJOINT | FRÉQUENCE | WORD-AGE | LAG-AGE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 365 | 44,059 % | 49,590 % | 50,059 % | 46,854 % | 47,396 % | 44,956 % | 42,511 % |
| 2016–2016 | 366 | 46,932 % | 52,573 % | 48,562 % | 49,414 % | 52,234 % | 48,452 % | 52,088 % |
| 2017–2017 | 365 | 46,597 % | 49,380 % | 46,416 % | 50,562 % | 51,945 % | 49,472 % | 50,255 % |
| 2018–2018 | 365 | 44,368 % | 51,843 % | 49,650 % | 50,056 % | 47,926 % | 47,468 % | 49,539 % |
| 2019–2019 | 365 | 51,005 % | 49,992 % | 48,545 % | 47,814 % | 54,545 % | 50,455 % | 47,364 % |
| 2020–2021 | 731 | 57,362 % | 52,119 % | 50,547 % | 49,095 % | 51,913 % | 50,541 % | 51,071 % |

2020–21 : AGE et âge disjoint différentes sur 99/731 tokens, âge et retard différents 329/731. AGE 50,547 vs LAST 57,362 %, borne −10,678 pp ; DISJOINT 49,095 %, FREQUENCY 51,913 %, WORD-AGE 50,541 %. Aucun avantage transporté. 2015 AGE bat descriptivement LAST et LAG mais pas FREQUENCY (borne −0,700 pp). L'âge d'une répétition est bien une information distincte de son comptage ; ces données ne prouvent pas qu'il détecte le régime prédictif. Deux bases anciennes LAST inversées après amorçage commun illustrent la fragilité de TRAIN, pas gain des motifs ; pas d'optimisation après observation. TWIN gelé non apparié, réserve fermée. [Protocole](PROTOCOL.md), [code](run.js), [agrégats](metrics.json).
