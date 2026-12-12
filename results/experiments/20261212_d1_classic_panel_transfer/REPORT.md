# J+1 · Les sept indicateurs restent sous TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Transfert du [panel H+1](../20261212_h1_classic_indicator_panel/REPORT.md), sans retoucher les indicateurs. **1 604 jours TRAIN** pour le correcteur fixe et **1 826 jours MONITOR** appariés (aucun repli par absence de données). TWIN reproduit ses cinq plis d’origine, sans remplacer le seuil directionnel.

| Version | Précision équilibrée | Corrections / nouvelles erreurs vs TWIN | Brier ↓ |
|---|---:|---:|---:|
| TWIN | 54,521 % | — | 0,247736 |
| H4 seul | 53,961 % | 50 / 61 | 0,247593 |
| D1 seul | 54,046 % | 88 / 94 | 0,247968 |
| H4 + D1 | 54,106 % | 93 / 98 | 0,247578 |
| H4 + D1 retardés de 24 h | 53,419 % | 106 / 123 | 0,247779 |

La fusion perd **0,415 point** face à TWIN (IC 95 % par mois **[−1,879 ; +0,931]**). Son avantage face au même calcul décalé reste compatible avec zéro **[−0,391 ; +1,815]**. Brier légèrement meilleur, direction non améliorée ; aucune promotion. Ni un nouvel identifiant de grammaire, ni une instruction de trading.

Contrôle des marqueurs de vraies clôtures UTC, empreinte et invariance du préfixe réussis. Rejeu avec `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Réserve 2022–26 fermée.
