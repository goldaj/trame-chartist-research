# D1 — Grand livre des deux rappels : la correction ne se transfère pas au lendemain

Le déséquilibre d’erreurs des 60 derniers jours résolus n’aide pas à corriger TWIN. Même cible Bitstamp, même repère, **1 826 jours** ; paramètres fixés avant calcul. Seuls les résultats strictement antérieurs à l’origine sont utilisables.

| Bras | Précision équilibrée | Brier | Corrigés / dégradés, non-hausse | Corrigés / dégradés, hausse |
|---|---:|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | — | — |
| Taux d’erreur par classe | 53,310 % | 0,248044 | 10 / 51 | 43 / 19 |
| Comptes bruts | 53,327 % | 0,247952 | 0 / 57 | 48 / 5 |
| Taux du bloc précédent | 53,920 % | 0,247940 | 17 / 46 | 46 / 24 |

Le recalage par taux corrige davantage de hausses, mais manque davantage de non-hausses. Face à TWIN : −1,211 point, IC mensuel apparié [−2,414 ; +0,073] points. Le bras retardé fait nominalement mieux que le bras récent, mais reste en dessous de TWIN (IC [−1,936 ; +0,785]). Le témoin à comptes bruts est aussi en dessous du repère (IC [−2,222 ; −0,131], descriptif). Aucun nouveau repère. Ne pas essayer d’autres fenêtres sur ces mêmes données pour effacer le résultat.

[Garde et protocole préalable](PROTOCOL.md) · [Code](run.py). `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/run.py` depuis la racine du laboratoire. Horloge UTC avant 2022, empreinte du repère, mutation des étiquettes non résolues, rappel identique et absence de correction sur le repère vérifiés ; trois sorties agrégées exactes. Pas de valeur par cas ni de réserve ouverte.
