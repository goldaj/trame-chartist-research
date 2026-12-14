# J+1 · XOR de contextes : le front change, pas la qualité de prévision

[Protocole gelé](PROTOCOL.md) · [Code](check.py) · [Métriques](metrics.json)

| Fit | Test | Origines | TWIN | XOR strict | Corrections / dégradations | Borne basse delta |
|---|---|---:|---:|---:|---:|---:|
| 2017–19 | 2020 | 366 | 56,696 % | 54,512 % | 8 / 15 | −4,037 pp |
| 2017–19 | 2021 | 364 | 55,838 % | 54,482 % | 7 / 12 | −3,483 pp |
| 2020 | 2021 | 364 | 55,838 % | 55,570 % | 0 / 1 | −0,791 pp |

2020 : 365 fenêtres complètes, 247 émissions strictes, 23 décisions changées pour le fit long. 2021 : 362 fenêtres, 262 émissions, 19 décisions changées pour le fit long, une pour le fit court. La permutation des prédécesseurs déplace 136/126 fronts sans battre TWIN en 2020/21. Le contenu face au contexte qui admet le signe diffère sur 13/20 tokens aux mêmes fronts, sans gain de précision. Les résultats du signe brut et du résidu strict sont identiques sur les plis comparés : pour un signe non nul et absent du contexte de comparaison, le résidu garde nécessairement le signe brut ; pour zéro, cela ne découle pas de la règle. OR, AND et prédécesseurs permutés ne battent pas non plus TWIN en précision équilibrée. Brier du strict légèrement inférieur pour le fit 2020 (0,249987 contre 0,249992), mais en sens contraire au score principal, sans valeur confirmatoire. Pas de transfert du découpage à J+1, réserver un essai d’amplitude à une autre règle plutôt que retoucher ce score.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py KRAKEN_BTC_USD_H1.csv TWIN_pre2022.npz` (empreintes dans le code). Aucun cours ou résultat unitaire publié. Réserve 2022–26 fermée.