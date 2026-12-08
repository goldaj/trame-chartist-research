# D1-425 RUBBERRIDGE
Donner quatre fois plus de poids à l'apprentissage aux cas où TWIN hésite, sans en retirer aucun du test. [Protocole](PROTOCOL.md) gelé avant calcul (`6f10700`), quatre ratios, 1 826 origines / 1 706 ajustables, seuil inchangé.

| Bras | Exactitude équilibrée | Brier | Corrections / dégradations |
|---|---:|---:|---:|
| Poids liés au seuil | 53,393 % | 0,247828 | 50 / 70 |
| Mêmes poids permutés | 53,885 % | 0,247887 | 64 / 75 |
| Poids unitaires | 53,826 % | 0,247767 | 48 / 60 |
| TWIN | 54,521 % | 0,247736 | — |

Écart face à TWIN −1,127 point (IC mensuel apparié 95 % [−2,192 ; −0,129]). Dans les 793 jours proches du seuil selon la médiane de TRAIN, la BA passe de 55,445 % à 52,849 % et l'IC apparié reste négatif ; les 120 changements du candidat sont dans cette zone. La comparaison directe avec les poids unitaires et permutés recoupe zéro : le lot montre une dégradation contre TWIN, pas une preuve isolée que la pondération en est la cause. Objectif 70 % non atteint, aucune réserve ouverte.

[Code](../../../research/token_grammar/rubberridge_d1.py) et [métriques](metrics.json). Fixtures : poids constants et Ridge identiques, affectation des poids non équivalente, label hors TRAIN sans effet, causalité d'horloge. Deux exécutions CPU : agrégats et sorties privées identiques octet pour octet.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.rubberridge_d1 daily425/a
```
