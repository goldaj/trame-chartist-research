# Factoriel : quels blocs diffuser dans le contexte riche ?

Préenregistrement `ea0f577b56db1e9f86d0ff5623452bfaddce5f37`, 504 fixtures kernel, 18/18 BA anciennes reproduites, 42 évaluations. λ=.5 fixé. HISTORY diffuse les sept signes anciens et garde attributs bougie/dernier signe, CANDLE diffuse quatre bits bougie et garde mot, BOTH-LOCK diffuse les onze bits hors dernier signe, BOTH tous les bits. 

| DEV | LAST | LOOKUP | HISTORY | CANDLE | BOTH-LOCK | BOTH | HISTORY-REV |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 | 50.568 | 48.927 | 49.210 | 45.154 | 47.814 | 47.597 |
| 2016 | 46.932 | 52.198 | 46.328 | 55.742 | 50.137 | 52.692 | 49.579 |
| 2017 | 46.597 | 51.864 | 50.607 | 52.113 | 54.141 | 55.262 | 48.041 |
| 2018 | 44.368 | 51.643 | 48.121 | 52.580 | 46.445 | 46.113 | 50.572 |
| 2019 | 51.005 | 54.825 | 54.312 | 53.415 | 52.135 | 53.065 | 47.166 |
| 2020–21 | 57.362 | 48.412 | 48.546 | 50.280 | 53.044 | 51.331 | 52.511 |

2020/21 : LOOKUP 48,412 %, HISTORY 48,546, CANDLE50,280, BOTH-LOCK53,044, BOTH51,331, LAST57,362. NLL se réduit de 1,90482 (LOOKUP) à .70873 (HISTORY), .81415 (CANDLE), .69263 (BOTH-LOCK). Ainsi lisser uniquement un bloc laisse des cellules rares et plus de mauvaise calibration; le lissage combiné fonctionne mieux contre le dictionnaire faible mais pas le témoin. HISTORY-REV 52,511 % vs HISTORY48,546, +30 bonnes réponses nettes, pas d'avantage de l'ordre original. CANDLE 2016 55,742 vs LAST46,932 (+28 nettes, borne+2,303), 2018 52,580 vs44,368 (+30, borne+3,848), puis échec en 2020/21. Pas de relation stable. Les différences de support entre anciens LAST à amorce plus courte ne changent pas la validité des comparaisons internes. Aucun réajustement ni promotion, réserve fermée, Bitstamp historique préexistant recherche non commerciale. Rejouer `node run.js prefix.csv` lignes1–3654; aucun prix, poids ou résultat individuel.