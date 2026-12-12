# J+1 : la mémoire des boucles ne bat pas le témoin retardé

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **1 823 jours TRAIN** avant 2017, **1 826 jours MONITOR** 2017–21. Une boucle horaire se ferme sur 1 103 de ces jours. Tous les cas restent comparables et chaque cible est vérifiée contre la vraie clôture UTC.

| Variante | Précision équilibrée | Corrections / nouvelles erreurs | Brier ↓ | IC 95 % vs TWIN, points |
|---|---:|---:|---:|---:|
| TWIN | 54,521 % | — | 0,247736 | — |
| Momentum | 54,555 % | 14 / 13 | 0,247621 | −0,435 à +0,517 |
| Géométrie | 54,571 % | 36 / 35 | 0,247547 | −0,772 à +0,851 |
| Pile présente | 54,393 % | 36 / 39 | 0,247628 | −1,009 à +0,721 |
| Pile de la veille | 55,046 % | 56 / 47 | 0,247483 | −0,611 à +1,607 |

Le signal frais n’améliore pas TWIN en direction et finit sous le témoin retardé. Le +0,525 point brut du témoin retardé est compatible avec zéro, malgré un Brier un peu meilleur. **Pas de candidat promu**. L’expérience H+1 avec persistance de la dernière fermeture n’est pas le même découpage que cette agrégation quotidienne.

Copier le [parseur](../20261212_h1_noncommuting_closure_coverage/check.py) près de ce script sous `closure_input.py` ; lancer depuis les historiques `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Test de préfixe et fixture UTC réussis. Pas de prix ni de prévisions par cas publiés, réserve fermée.