# D1-618 SEAMROBUST — reconnaître un motif qui survit à la couture

**Ajouter la robustesse aux déplacements de couture dégrade la direction.** Sur 1 706 jours ajustés, un seul conserve le motif de trois blocs dans les quatre coupes à la fois pour les deux canaux. Le modèle reçoit néanmoins les fractions partielles, pas seulement la parfaite invariance.

| Variante | Équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 / 0 |
| Marges seules | 53,597 % | 0,247772 | 71 / 87 |
| Phase 0 seule | 53,851 % | 0,248257 | 136 / 148 |
| Robustesse témoin permutée | 52,461 % | 0,248627 | 136 / 173 |
| Robustesse de la vraie séquence | 51,368 % | 0,249060 | 126 / 182 |

1 826 origines communes. Écart vs phase 0 seule −2,483 points, IC mensuel 95 % [−3,789 ; −1,267] ; vs TWIN −3,153 [−5,276 ; −1,094] ; vs permutation −1,093 [−2,828 ; +0,534]. La permutation conserve l'inventaire des signes et échange les champs de robustesse, pas les ancrages phase 0. Les quatre coupes sont fortement recouvrantes ; les rapports restent des mesures par jour, pas quatre observations indépendantes. Cette notion stricte de motif robuste ne constitue pas un signal utile avec le décodeur utilisé.

[Protocole préalable](PROTOCOL.md) · [métriques](metrics.json) · [code](../../../research/token_grammar/seamrobust_d1.py). Python 3.12.16 / NumPy 2.3.5. Depuis la racine : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.seamrobust_d1 sortie`. Vérifié : inventaire, cohérence des phases et mutation future. Exécutions 0,57 et 0,47 s, JSON et archives privées exacts. Aucun score de prochain symbole, ni réserve 2022–26, ordres ou rentabilité.