# H+1 · Les motifs d’édition symétrisés changent les tokens mais pas le plafond observé

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 26 278 heures d’entraînement dont 12 527 précoces communes. En M5, le couple symétrisé rééquilibre A/B (3 051/2 978 et 3 101/3 202), et change le verdict terminal sur 5 815 et 5 836 fenêtres. Les deux bras précoces restent sur **4 197 / 4 148** mêmes activations.

| BA par année d’origine | 2020, 8 760 heures | 2021, 8 759 heures |
|---|---:|---:|
| CUT local | 56,819 % | **53,813 %** |
| Motif initial terminal | **57,003 %** | 53,688 % |
| Motif symétrisé terminal | 56,713 % | 53,619 % |
| Motif initial précoce commun | 56,925 % | 53,711 % |
| Motif symétrisé précoce commun | 56,645 % | 53,617 % |
| Signe des comptes, précoce commun | 56,754 % | 53,598 % |

Le meilleur bras 2020 ajoute **+0,184 point** (62 corrections/46 dommages), borne basse −0,063, puis perd **−0,125** en 2021. Aucun gain stable, ni confirmation de l’avantage causal des frontières. La symétrie rapproche les fréquences sans améliorer la direction. Garde UTC avant fit, trie de motifs, dates de réserve exclues. Rejeu `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_M1 CUT_NPZ`. Aucun prix ou cas publié.
