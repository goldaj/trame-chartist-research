# H1 · Recalibrer CUT avec ses erreurs à la même heure UTC

**53,270 % contre 55,714 % CUT.** Sur 43 800 origines, 43 440 ont les sept résidus des trois bras. Ailleurs, toutes les variantes conservent CUT. Aucun ajustement ni seuil sélectionné après mesure.

| Décalage appliqué à CUT | Précision équilibrée | Corrections / dommages | Brier |
|---|---:|---:|---:|
| Aucun | 55,714 % | — | 0,245642 |
| Sept jours, même phase UTC | 53,270 % | 6 031 / 7 096 | 0,253903 |
| Sept jours, 12 h plus tôt | 53,347 % | 5 986 / 7 019 | 0,253202 |
| Sept clôtures horaires récentes | 52,468 % | 6 315 / 7 730 | 0,254668 |

Même phase : −2,445 points, intervalle bootstrap mensuel apparié [−3,004 ; −1,868]. Les résidus à phase constante ne surpassent pas le témoin déphasé ; ne pas retenir cette recalibration brute. L’ampleur du correctif n’est pas estimée en TRAIN, donc le résultat ne tranche pas une hypothèse distincte préspécifiée d’interaction entre source indépendante et phase UTC. Aucun nouveau découpage ni amélioration confirmée.

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). Deux exécutions identiques, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <archive CUT H1>`. Chaque résidu est issu d’une clôture au plus tard à t−2 h si t est la clôture cible ; les trous ne sont pas comblés et la réserve reste fermée.
