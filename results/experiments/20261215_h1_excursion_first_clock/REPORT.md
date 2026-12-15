# H+1 · Dater le premier rebond ne suffit pas à prévoir le suivant

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,683 % | 53,997 % |
| Amplitudes + dates de premier passage | 56,718 % | 53,904 % |
| Amplitudes + présence du passage sans date | 56,656 % | 53,947 % |
| Amplitudes + dates avec pas inversés par bloc | 56,484 % | 53,824 % |

Inverser les pas à l'intérieur des blocs modifie le codage des dates sur 17 448 des 17 519 heures. Les dates observées battent ce témoin, mais en 2021 la seule information « seuil atteint ou non » fait un peu mieux ; les retours seuls restent aussi au-dessus. Réparations et dégradations du bras dates : 46/55 en 2020, 83/75 en 2021. IC95 % vs CUT −0,286 à +0,093 puis −0,202 à +0,398 point. Ni nouveau seuil ni choix après coup.

[Protocole](PROTOCOL.md) fixé à `c84f797f0fabadf590dce4cb619aa402fe2f95ba`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. Collision de dates et mutation tardive vérifiées, 8 755 dates TRAIN, réserve intacte.