# VALID : un signe stable au changement d’ancre ne rend pas TWIN plus juste

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu : préparer les caches épinglés `input/` et `daily39/`, puis `python research/trame_parallel/valid_midnight_marker.py && python check.py` avec `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1`. Reproduction de la cible d’origine et disponibilité des trois ancrages historiques : 1 826/1 826. Diagnostic après coup, jamais en entrée d’un modèle.

| Amplitude centrale absolue (log) | Jours | Signe sensible à l’ancrage ±1 h |
|---|---:|---:|
| < 0,5 % | 303 | 176 (58,1 %) |
| 0,5–1 % | 262 | 76 (29,0 %) |
| 1–2,5 % | 512 | 79 (15,4 %) |
| ≥ 2,5 % | 749 | 11 (1,5 %) |

TWIN marque **54,341 %** équilibrés sur les 1 484 jours stables et **54,938 %** sur les 342 autres. Pour le placebo, on conserve le poids global de chaque classe, puis on le renormalise au sein de chaque groupe stable/instable ; cet autre écart vaut **−1,496 point**. Les rotations dans mois × classe vraie donnent en moyenne +1,990 pt, intervalle descriptif [−3,595 ; +7,346] ; avec amplitude appariée, +1,183 pt [−2,711 ; +4,805]. Seulement 702 cas dans les 152 strates mixtes après appariement (447 strates au total). L’écart observé n’établit aucun effet propre de la stabilité au-delà de ces facteurs. La sensibilité est surtout liée aux petits mouvements dans ce lot ; **on ne peut ni filtrer ces jours à l’avance avec ce diagnostic ni changer les labels TEST**. Aucun ajustement ou accès à la réserve.
