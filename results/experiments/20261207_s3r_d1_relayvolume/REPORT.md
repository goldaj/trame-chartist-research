# D1-224 RELAYVOLUME : le volume de la veille ne donne pas la bonne cadence

[Protocole](../../../research/s3r_d1/PROTOCOL_224_RELAYVOLUME.md) gelé à `d1ccf46532080701c27ab6c9e2ab6157590c2902` ; six champs, signe et efficacité du retour pondérés par le volume de la veille aux mêmes heures (trois sessions UTC). 1 826 jours Bitstamp 2017–21, mêmes plis et embargo de 20 jours que TWIN.

| Bras | Direction équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Volume veille aux mêmes heures | 52,775 % | 0,248079 | 137 |
| Volume du jour | 52,283 % | 0,248043 | 127 |
| Volume veille décalé de 3 h | 52,461 % | 0,247876 | 321 |

Écart vs TWIN −1,746 point, IC95 % apparié mensuel [−3,126 ; −0,430], aucune année sur cinq gagnée. L'utilisation du volume antérieur à la même cadence ne justifie pas une nouvelle promotion. Plafond de variation des décisions : 7,54 points ; trop peu de corrections possibles pour 70 % à partir du TWIN actuel, même dans ce test avec sélecteur idéal.

`python -m research.s3r_d1.relayvolume_d1_224 --out daily224` ; deux replays CPU identiques. Fixtures volume nul, rotation, échelle, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
