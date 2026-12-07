# D1-222 MASONRY : la migration des niveaux occupés ne bat pas TWIN

[Protocole](../../../research/s3r_d1/PROTOCOL_222_MASONRY.md) à `6ae163425f9c63bcfc3ad9df662b8490ba5b4215`. Mesure le taux de recouvrement par les fourchettes de clôtures horaires, à sept niveaux de la journée terminée (équidistants en log-prix). Pas de volume. 1 826 jours Bitstamp 2017–21 ; mêmes plis et embargo de 20 jours que TWIN.

| Bras | Direction équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Densités récentes moins anciennes | 53,657 % | 0,248133 | 355 |
| Densités statiques | 52,759 % | 0,248157 | 316 |
| Fourchettes des seuls corps | 53,554 % | 0,247678 | 285 |

Écart vs TWIN : −0,864 point, IC95 % apparié mensuel [−2,692 ; +0,999], deux années sur cinq. Aucun gain qualifié malgré 19,4 % de la masse équilibrée de décisions modifiée. Les fourchettes sont tirées des clôtures horaires, pas des extrêmes observés en continu.

`python -m research.s3r_d1.masonry_d1_222 --out daily222` ; deux replays CPU identiques. Fixtures de strate, invariance à l’échelle, causalité et trou. Aucun vecteur individuel publié ni réserve ouverte.
