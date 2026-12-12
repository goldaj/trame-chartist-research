# Quatre heures de mémoire : pas de gain établi face à CUT

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). **6 959 origines TRAIN** avant 2017, **43 800 origines MONITOR** 2017–21 ; masque de correction **8 161 origines**. Même cible, même seuil et aucune prédiction écartée. Entrées historiques et référence épinglées ; direction et causalité contrôlées directement aux clôtures UTC.

| Variante | Précision équilibrée | Corrections / nouvelles erreurs | Brier ↓ | IC 95 % apparié vs CUT, points |
|---|---:|---:|---:|---:|
| CUT | 55,714 % | — | 0,245642 | — |
| Géométrie | 55,736 % | 55 / 46 | 0,245650 | −0,019 à +0,064 |
| Pile | 55,745 % | 56 / 43 | 0,245649 | −0,012 à +0,072 |
| Pile précédente | 55,736 % | 56 / 47 | 0,245651 | −0,022 à +0,067 |

La pile entière ajoute **+0,031 point** à CUT, mais l'intervalle par mois inclut zéro et le Brier se dégrade légèrement. L’écart d’environ **+0,009 point** de pile contre géométrie seule inclut aussi zéro (−0,002 à +0,023). Cela ne valide pas le résidu comme signal prédictif et ne justifie pas de le promouvoir ou de régler ses paramètres sur les mêmes données. Pas de score à 60 %.

Copier le [parseur](../20261212_h1_noncommuting_closure_coverage/check.py) près de ce script sous `closure_input.py`, lancer depuis les historiques `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python chemin/check.py`. Durée 2,08 s. Aucune réserve ni prévision par cas publiée.