# H+1 · Les surprises de funding ETH ne battent pas les retours du BTC

| Bras | S1 2021 (4 344 h) | S2 2021 (4 415 h) |
|---|---:|---:|
| CUT local | 52,643 % | 54,962 % |
| Retours BTC seuls | 53,032 % | 54,712 % |
| Âge du règlement ETH | 52,941 % | 54,688 % |
| Niveaux ETH réglés | 52,900 % | 54,663 % |
| Surprises ETH réglées | 53,007 % | 54,733 % |
| Surprises plus anciennes | 52,915 % | 54,688 % |

Écart vs CUT de la surprise +0,364 puis −0,229 point ; IC95 % −0,124 à +0,847 et −0,630 à +0,159. Écarts vs retours seuls −0,024 puis +0,021 point. Les heures où un même règlement est disponible ne sont pas des événements indépendants. Les sept heures qui suivent le règlement ne sont pas des prédictions de la valeur du règlement, déjà fixée. Aucun signal reconnu pour l'arbitre.

[Protocole](PROTOCOL.md) fixé à `491c40ae05f0862863cfae65300de6fdb926a8a2`, [mesures et empreintes](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_BTC_1H CUT_NPZ DOSSIER_ETHUSDT_FUNDING`. 8 586 origines TRAIN, 4 279/4 365 fenêtres éligibles, CUT ailleurs. Correction de l'import avant fit, fixtures d'heure limite et mutation tardive passées. Aucune réserve ouverte.