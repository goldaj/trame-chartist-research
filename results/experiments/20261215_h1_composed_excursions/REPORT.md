# H+1 · Les excursions se composent exactement, mais ne battent pas les retours

| Bras | 2020 (8 760 h) | 2021 (8 759 h) |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Retours seuls | 56,683 % | 53,997 % |
| Extrema | 56,772 % | 53,916 % |
| Extrema + chutes/rebonds ordonnés | 56,693 % | 53,936 % |
| Extrema + chutes/rebonds du témoin à blocs inversés | 56,787 % | 53,929 % |

La composition redonne bien le calcul brut sur toutes les fenêtres vérifiées. Inverser les pas à l'intérieur des blocs modifie les traits ordonnés sur 17 465 des 17 519 heures, sans modifier les extrema d'origine servis au modèle. Ni gain directionnel stable ni écart utile vs ce témoin (en 2021 +0,007 point seulement). En 2021 le témoin a même un Brier plus bas que le bras ordonné. Résumé compact utile pour calculer des agrégats, pas une preuve d'information future.

[Protocole](PROTOCOL.md) fixé à `1fb9a2d8664cc0828ab80052910f39552290dfaf`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py`. Fixtures et garde causale passées, 8 755 origines TRAIN, réserve intacte.