# Kraken J+1 : l’écart future–spot ne fait pas mieux que TWIN

[Protocole gelé](PROTOCOL.md), 75 jours d'apprentissage et **91 jours appariés** d'octobre à décembre 2021. Contrôle : 1 826 étiquettes TWIN identiques aux vraies clôtures BTC/USD à minuit, absence de données 2022–26, et inversion des labels MONITOR sans aucun effet sur les prédictions.

| Bras | Précision équilibrée | Brier | Corrections / nouvelles erreurs |
|---|---:|---:|---:|
| TWIN | 58,21 % | 0,25100 | 0 / 0 |
| Deux blocs d’écart | 51,71 % | 0,25327 | 11 / 17 |
| Niveau | 52,66 % | 0,25113 | 12 / 17 |
| Deux blocs retardés d’un jour | 45,99 % | 0,25707 | 6 / 17 |
| Table sans signal Kraken | 58,21 % | 0,24980 | 0 / 0 |

Écart du candidat −6,50 points, intervalle bilatéral par semaines [−16,42 ; +1,93]. Le candidat dépasse le retard mais pas le niveau simple ni TWIN, et dégrade aussi le Brier. L'hypothèse de découpage testée n'est pas retenue. La fenêtre est courte : ne pas généraliser à Kraken ou à d'autres régimes. 58,21 % est le score TWIN sur ce lot, pas le repère complet J+1, qui reste 54,52 %.

[Code](run.py), [résultats agrégés et empreintes](results.json). Rejouer depuis la racine d'un checkout de la recherche : `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python results/experiments/20261211_d1_kraken_basis_pilot/run.py july aug-dec`, avec le [panneau qualifié](../20261211_h1_kraken_basis_panel/REPORT.md) et les entrées BTC archivées de TRAME. Aucun prix ou résultat par cas redistribué.
