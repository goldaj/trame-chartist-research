# Transfert horaire de la surprise préquentielle

Protocole préalable [0048273](https://github.com/goldaj/trame-chartist-research/commit/0048273cf48831a9e1e178ac078c189cc79ae500). 8385 TRAIN/2908 TEST, 16 SHA Bitstamp natives. Les compteurs de contexte sont conservés à travers les interruptions mais aucune variation ou mot n'enjambe un trou. Premier signe après nouveau bloc sert de début de séquence après clôture, chauffe de 365 exemples. Première couche score avant réponse puis update après observation, deuxième couche gelée. Fixtures préfixe, KT et trou, deux calculs identiques : PASS.

| Bras | BA % | Borne basse Δ LAST pp | Changements | Réparations / dommages | Bins |
|---|---:|---:|---:|---:|---|
| LAST | 55.974 | 0.000 | 0 | 0/0 | — |
| Q0 | 55.974 | 0.000 | 0 | 0/0 | 0/2908/0 |
| Q1 | 55.974 | 0.000 | 0 | 0/0 | 0/2908/0 |
| Q4 | 55.974 | 0.000 | 0 | 0/0 | 218/2408/282 |
| Q8 | 55.974 | 0.000 | 0 | 0/0 | 416/1971/521 |
| DIFF | 55.974 | 0.000 | 0 | 0/0 | 741/1365/802 |
| SUPPORT | 54.161 | -3.020 | 567 | 263/304 | 14/1811/1083 |

Les Q0/Q1 toujours dans le bin central, et malgré une diversité de Q4/Q8/DIFF sur le moniteur, **les six bras LAST/Q0/Q1/Q4/Q8/DIFF produisent exactement les mêmes 2908 décisions (55,974 %)**. Le support désormais plus élevé du mot 8 (1083 origines avec ≥50 occurrences) donne un token distinct ; SUPPORT change567 directions mais perd1,813 point, 263 réparations/304 dommages, borne−3,020. Le feedback et la surprise ne fournissent pas de correction utile, même avec plus de cas qu'à J+1. Aucun retune, CUT non apparié, réserve fermée, aucune promotion. 

Reproduction `python runner.py <2018 Q1/Q2> <2018 Q3> <2018 Q4> <2019 quatre mois>`, résultats agrégés seuls.
