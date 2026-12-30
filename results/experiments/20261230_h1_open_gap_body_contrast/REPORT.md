# Écart d'ouverture et corps H+1

**Résultat négatif.** [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/cb6b65151ea272a7f793705c6dccab6367f848a5) · [Code](run.py) · [Agrégats](results.json). 88/88 BA parent identiques, 12 nouveaux scores, 100 scores/rejeux. 16 SHA, 125 géométries, 6 561 mots dont 4 122 contrastes binés changent sous rotation, 364 préfixes causaux ; deux sorties identiques (15,374 s / 15,097 s), SHA-256 `f624e24650467ab32ca18cb1741477d6ec8edeca3a6696d82aaba2fc20e2a49b`. CPU un thread.

| Bras | Août–sept. BA % | Nov.–déc. BA % | Codes distincts SIGNED récents /1335 | Changements vs LAST récents | Plafond double récent % |
|---|---:|---:|---:|---:|---:|
| LAST | 54,954 | 57,019 | — | — | — |
| COUNT8 | 55,268 | 57,022 | — | — | — |
| GAP-SIGN | 54,954 | 57,019 | 1091 | 0 | 57,947 |
| GAP-SIGN-ROT | 54,954 | 57,019 | 1079 | 0 | 57,109 |
| BODY-SIGN | 54,045 | 56,395 | 1081 | 39 | 57,019 |
| BODY-SIGN-ROT | 54,438 | 57,076 | 1085 | 44 | 57,076 |
| GAP-BODY-CONFLICT | 54,954 | 57,019 | 1068 | 0 | 57,019 |
| GAP-BODY-CONFLICT-ROT | 54,954 | 57,019 | 1026 | 0 | 57,156 |

GAP-SIGN et GAP-BODY-CONFLICT, et leurs rotations, reproduisent exactement LAST dans les deux fenêtres (8/12 alias), malgré 1 026–1 109 codes différents de SIGNED. Tous les bras ont 1 335/1 335 origines doublement soutenues. BODY-SIGN fait 54,045 puis 56,395 %, sous les témoins. Sur la dernière fenêtre : 39 décisions modifiées, 15 réparations de classe1 et 24 dommages de classe0 ; borne appariée −1,301 pp contre LAST, −1,321 contre COUNT8, −1,648 contre rotation. Le témoin BODY-SIGN-ROT fait 57,076 % (+0,057 pp vs LAST, borne −0,811), 22 réparations et 22 dommages. L'écart d'ouverture réel a le plus haut plafond double 57,947 % dans la fenêtre récente, mais n'en exploite aucune correction par rapport à LAST. Aucun score, plafond double ou borne positive contre LAST/COUNT8 ne satisfait les critères ; 0/12 BA ou plafond ≥60 %, 0/12 bornes positives LAST et 0/12 COUNT8. Les relations à l'ouverture ne fournissent pas, dans cette représentation, de gain de décision robuste.

L'identité (O−Cpréc)+(C−O)=C−Cpréc ne garantit pas indépendance, et l'écart de deux bougies n'est pas une mesure de discontinuité de transactions. Pas de nouveau seuil, pas de promotion, réserve fermée. Rejouer `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python run.py BTC_H1_2018H1 BTC_H1_2018Q3 BTC_H1_2018Q4 BTC_H1_2019`. Quatre dossiers des réponses mensuelles Bitstamp déjà qualifiées, SHA dans le code ; aucun prix, résultat par origine ou poids publié. Pas de conclusion financière.
