# H+1 : même une fenêtre généreuse de bulletins BSEE plafonne à 59,154 %

[Protocole](PROTOCOL.md) · [Code](check.py). Les 125 dates officielles du [lot J+1](../20261212_d1_bsee_storm_cover_ceiling/REPORT.md) sont reportées sur les mêmes **43 800 origines** H+1. CUT : **55,714 %**. Le plafond corrige toutes les erreurs CUT couvertes et n’en introduit aucune.

| Masque | 24 h : heures / erreurs / plafond | 48 h : heures / erreurs / plafond |
|---|---|---|
| Date certaine, lendemain 06 h UTC | 3 000 / 1 319 / 58,724 % | 3 312 / 1 442 / 59,006 % |
| Horaire indicatif, même jour 18 h UTC | 3 000 / 1 326 / 58,740 % | 3 312 / 1 448 / 59,019 % |
| Intersection | 2 844 / 1 261 / 58,592 % | 3 156 / 1 383 / 58,870 % |
| Union | 3 156 / 1 384 / 58,872 % | 3 468 / 1 507 / **59,154 %** |

Les origines localement différentes comptent : mêmes volumes d’heures mais pas mêmes erreurs aux deux horloges. Même l’union des deux horloges ne suffit pas pour l’objectif. Cela ne borne pas un régime énergétique continu ni une autre source. Pas de score ajusté, pas de profit ni de lien causal établi. La [qualification BSEE](../20261212_world_bsee_gulf_shutin_clock/REPORT.md) distingue les deux horloges et les deux matières.

Copier le [code D1](../20261212_d1_bsee_storm_cover_ceiling/check.py) près du script sous `bsee_dates.py`; depuis le cache BTC `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Timestamps et cibles CUT vérifiés contre les clôtures Bitstamp, 0,54 s, réserve fermée.