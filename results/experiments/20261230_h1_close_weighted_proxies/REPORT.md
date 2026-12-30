# H+1 — ancres de clôtures pondérées par volume

**Résultat : écarté.** [Protocole](PROTOCOL.md), [code](run.py) gelés dans 087b05ecb7f5f3ff49f753965e49361ef744df7a. 60/60 BA parent identiques, 16 nouveaux scores, 76 au total. [Agrégats](results.json) : SHA-256 `4acca3c0ad76596ccfa81153eb54d92610ae920f2c6ab96f4dc16c1b69317f3d`, 181 038 octets ; deux reprises identiques en 15,802 / 14,600 s, 16 SHA, 6 561 nouvelles fixtures dont 2 384 / 2 496 / 4 468 contrastes avec rotation après bin, 364 préfixes inchangés. Tous les poids sont les volumes des bougies closes ; les prix de transactions ne sont pas observés, ce n'est pas le VWAP.

| Bras | Août–sept. BA % | Nov.–déc. BA % | borne Δ LAST récente pp | plafond double récent % |
|---|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — |
| COUNT8 | 55,268 | 57,022 | — | — |
| PROXY-MEAN | 54,965 | 57,443 | -0,565 | 57,500 |
| PROXY-MEAN-ROT | 54,450 | 56,740 | -1,376 | 57,505 |
| PROXY-MEDIAN | 54,729 | 56,897 | -0,978 | 57,495 |
| PROXY-MEDIAN-ROT | 53,892 | 56,643 | -1,452 | 57,052 |
| PROXY-TILT | 54,811 | 56,410 | -1,584 | 57,019 |
| PROXY-TILT-ROT | 54,954 | 57,019 | 0,000 | 57,019 |
| EQUAL-MEAN | 54,142 | 57,393 | -0,641 | 57,466 |
| EQUAL-MEDIAN | 54,465 | 57,143 | -1,021 | 57,143 |

PROXY-MEAN récent 57,443 % vs LAST 57,019 %, 50 réparations classe 1 et 46 dégradations classe 0, aucune réparation classe 0 ni dégradation classe 1 ; borne appariée −0,565 pp LAST, −0,538 COUNT8, −0,184 rotation. Premier lot 54,965 %, borne −1,104 LAST. L'ancre égal poids donne 57,393 % récent et 54,142 % ancien ; écart nominal de la pondération à volume récent seulement +0,050 pp, pas de test apparié spécifique vs égal poids enregistré. Sans gain robuste contre LAST/COUNT/rotation, pas de promotion. 
PROXY-TILT-ROT reproduit exactement LAST dans les deux fenêtres malgré 1 066 / 1 089 codes différents de SIGNED. PROXY-TILT réel 54,811 / 56,410, bornes LAST −1,081 / −1,584. Plafond maximal sous double support 57,505 % sur MEAN-ROT récent (réel 56,740 %). 0/16 borne positive contre LAST ou COUNT8, aucun BA ou plafond soutenu ≥60 %, 2 alias exacts LAST. Le signal de répartition de volume n'apporte pas de correction stable. Pas de promotion, réserve 2022–26 fermée ; CUT gelé descriptif, non reproduit ici.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_2018S1 BTC_2018T3 BTC_2018T4 BTC_2019 > results.json`. Quatre dossiers des réponses horaires Bitstamp déjà qualifiées, hashes dans run.py, aucun téléchargement supplémentaire. Aucun prix, poids, prévision individuelle publié.
