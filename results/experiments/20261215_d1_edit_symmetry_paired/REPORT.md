# D1 · Motifs symétrisés : un petit écart exploratoire qui ne se reproduit pas

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Les deux couples changent le verdict terminal 233 fois sur 366 dates en 2020, et 259 sur 364 en 2021. Le couple symétrisé réduit le déséquilibre de fréquence A/B (117/128 puis 131/126, contre 85/162 puis 71/157). Le bras précoce commun est limité aux **187 et 168** jours où les deux couples sont fixés avant le pas 8. TRAIN précoce apparié : 558 fenêtres, chaque bras reçoit exactement les mêmes dates.

| Précision équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN local | 56,696 % | 55,838 % |
| Initial terminal | 56,696 % | 56,107 % |
| Initial précoce, dates communes | 56,046 % | 55,032 % |
| Symétrisé terminal | 54,983 % | 52,504 % |
| Symétrisé précoce, dates communes | 57,875 % | 55,533 % |

Le symétrisé précoce varie de **+1,179 point** en 2020 (14 corrections, 9 dommages) à **−0,305 point** en 2021 (11, 12). Bornes basses −1,679 et −1,922 point ; Brier pire les deux années. Le terminal symétrisé perd davantage que le précoce ; aucun gain stable à promouvoir. Ce test contrôle les dates d’activation et le dernier pas transmis, pas le jour exact où chaque motif a été définitivement fixé.

Garde UTC avant fit, trie exact, aucun prix, cas ou accès réservé. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 TWIN_NPZ`.
