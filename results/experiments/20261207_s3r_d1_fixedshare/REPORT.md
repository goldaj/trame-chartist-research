# D1-348 · FIXEDSHARE : même arbitrage qu’à H+1

Les archives des 40 candidats de D1-335 sont inchangées. Au lieu de choisir une unique grammaire, le modèle pondère leurs probabilités et celle de TWIN et ne met à jour ses poids qu’à partir de cibles révélées depuis au moins vingt jours. Environ **24,52 experts effectifs** sur 41 contribuent typiquement à la prédiction conditionnelle, contre 26,84 dans le modèle sans état. Le mécanisme optimise une perte de probabilité, pas la décision montée/descente elle-même.

| Bras (1 826 jours) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Uniforme | 54,054 % | 0,247687 |
| Pondéré sans état | 54,385 % | 0,247666 |
| État de la semaine précédente (−7 j) | 53,783 % | 0,247703 |
| Pondéré et conditionnel | 54,038 % | 0,247496 |

Le vrai état change 126 décisions. Il améliore le score probabiliste en point estimé mais perd **0,483 point de direction** face à TWIN (IC [−1,972 ; +1,043] points) et **0,347 point** face aux poids globaux. Le constat direction/Brier rejoint H1-432 sans démontrer d’avantage indépendant. Ne pas retoucher les taux de mise à jour sur ce lot.

[Code](../../../research/token_grammar/fixedshare_d1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures : premier moment d’actualisation, invariance aux labels futurs ; deux relectures identiques. Réserve fermée.