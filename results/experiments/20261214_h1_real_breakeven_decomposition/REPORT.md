# H+1 · Décomposer le taux nominal ne bat pas CUT

Protocole préalable fe136cccabf23851576982df81a047ec570bf567. 17 442 h TRAIN, 17 519 MONITOR dont 11 278 à point frais, probabilités CUT intactes ailleurs. Mêmes closes Cboe et taux nominaux et réels du Trésor avant la rupture de décembre 2021. Compensation = nominal moins réel, pas une mesure pure des anticipations. Horloges conservatrices conventionnelles, réserve indemne.

| BA, repli inclus | Premier minuit local | Une séance plus tard |
|---|---:|---:|
| CUT gelé | 55,305 % | 55,305 % |
| Socle âge + VIX + résidu VXTLT | 55,209 % | 55,228 % |
| + 10 ans nominal | 55,174 % | 55,165 % |
| + 10 ans réel | 55,248 % | 55,170 % |
| + compensation seule | 55,014 % | 55,263 % |
| + réel et compensation séparés | 55,020 % | 55,237 % |

Le duo cause 292 réparations et 343 nouvelles erreurs au premier horaire. Son delta par blocs vs CUT est [−0,496 ; −0,067] pp, vs nominal [−0,325 ; +0,018] pp (percentiles 5–95). Une séance plus tard tous les intervalles traversent zéro. La compensation seule change de classement avec l'horloge, ce qui empêche de la traiter comme un signal stable. Ce test n'attribue aucune causalité économique aux taux et ne permet pas de choisir le retard après coup. Aucun score unitaire publié et aucun accès à la réserve.
