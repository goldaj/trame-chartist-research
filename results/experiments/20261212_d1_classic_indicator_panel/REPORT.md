# J+1 : le panneau classique ne dépasse pas TWIN

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). Mêmes sept ratios/oscillateurs que le [test horaire](../20261212_h1_classic_indicator_panel/REPORT.md), sans réglage supplémentaire. **1 624 jours TRAIN**, **1 826 jours MONITOR** avec données complètes pour tous les bras ; les clôtures UTC et l’absence de lecture du lendemain sont vérifiées.

| Variante | Précision équilibrée | Corrections / nouvelles erreurs | Brier ↓ |
|---|---:|---:|---:|
| TWIN | 54,521 % | — | 0,247736 |
| H4 seul | 53,910 % | 50 / 62 | 0,247605 |
| D1 seul | 54,038 % | 89 / 95 | 0,247975 |
| Panneau H4+D1 | 54,114 % | 93 / 98 | 0,247587 |
| Signes H4+D1 seuls | 52,843 % | 86 / 115 | 0,247252 |
| Panneau retardé | 54,538 % | 116 / 114 | 0,247842 |

Le panneau joint perd **0,406 point** contre TWIN (IC **−1,853 à +0,965**). Les seuls signes abaissent le Brier mais dégradent la classification avec le seuil historique, de **−1,678 point** (IC **−3,281 à −0,075**). Le témoin retardé est quasi identique en score à TWIN, pas de nouveau candidat. Cela ne mesure pas un avantage de stratégie ni le fonctionnement du bot, qui n'a pas été modifié. Le modèle J+1 multi-actifs gelé est distinct.

Copier le [code H+1](../20261212_h1_classic_indicator_panel/check.py) près du script sous `tech_input.py`. Depuis le cache, `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Aucun prix ou cas individuel publié, aucune réserve.