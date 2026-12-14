# WEI H+1 : +0,065 point avec les pentes à âge égal, non confirmé

Précision équilibrée sur **8 759 origines horaires 2021**, TRAIN 2020, repli CUT hors des fenêtres de 24 h.

| Bras | Précision | Réparations / dégradations | Borne basse 95 % du delta CUT |
|---|---:|---:|---:|
| CUT | 53,813 % | — | — |
| Pente à âge égal | 53,879 % | 100 / 94 | −0,183 pt |
| Pente mixte | 53,768 % | 42 / 47 | −0,210 pt |
| Âge d’édition sur mêmes fenêtres | 53,698 % | 61 / 71 | −0,357 pt |
| Révision à samedi constant | 53,617 % | 13 / 30 | −0,329 pt |
| Âge d’édition sur mêmes révisions | 53,779 % | 3 / 6 | −0,080 pt |

La comparaison des pentes porte sur les mêmes **1 056 origines actives, soit 44 éditions** (36 TRAIN). Les bras de révision en couvrent 1 170 sur 49 éditions (inclut une édition de 2020 disponible en 2021). La meilleure variante centrale ne se détache pas de CUT avec le bootstrap et détériore le Brier (0,248431 contre 0,248218). À J+1 la même famille à âge égal avait fait moins bien que TWIN. Ne pas promouvoir ni rallonger la fenêtre sur la base de ce lot.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py WEI_EDITION_CSV CUT_NPZ`. Inputs vérifiés, pas de sortie par origine ni réserve ouverte.