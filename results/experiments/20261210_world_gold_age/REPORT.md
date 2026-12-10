# WORLD · Un décalage d’une heure change plus d’un tiers des mots BTC/PAXG
Sur **11 477** fenêtres appariées (parmi 11 688 origines de septembre 2020 à décembre 2021), on recalcule la même grammaire sur BTC/USDT et sur BTC exprimé en PAXG, avec un prix PAXG contemporain ou volontairement décalé dans le passé. Tous les bras ont des clôtures exactes à l’horloge choisie ; les quatre heures PAXG sans échange sont exclues par le lecteur, pas assimilées à zéro rendement.

| Dénominateur PAXG | Même signe que BTC/USDT | Même mot que BTC/USDT | Mot différent du ratio contemporain |
|---|---:|---:|---:|
| Contemporain | 89,02 % | 72,39 % | — |
| Retard 1 h | 89,79 % | 74,04 % | 34,91 % |
| Retard 6 h | 88,98 % | 72,98 % | 37,88 % |

Le signe conserve beaucoup du bloc USD/USDT, mais les détails du mot réagissent fortement à l’âge du dénominateur. Un test de ratio ne devrait donc jamais mélanger sans étiquette des cours simultanés et reportés, même si les signes agrégés paraissent stables. Aucun avantage directionnel n’est déduit. PAXG est le proxy négocié ici, pas l’or spot ; rien n’est extrapolé avant sa disponibilité.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/world_gold_age.py) · [Agrégats et SHA](metrics.json). Deux exécutions identiques ; aucun prix ou fichier par cas publié. Reproduire : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/world_gold_age.py`. Réserve fermée.
