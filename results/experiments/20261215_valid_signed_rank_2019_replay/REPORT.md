# BTC J+1 : le rang signé ne réplique pas en 2019

Sur **365 jours 2019** avec 710 jours de TRAIN et le seuil TWIN d’origine, les cinq symboles signés font **51,937 % contre 52,500 % pour TWIN**. Les neuf signés font **51,720 %**, contre **52,285 %** pour les neuf globaux. Les cinq signés dépassent les cinq globaux (**50,325 %**) mais avec Brier plus mauvais que celui de TWIN et des cinq globaux. L’IC apparié cinq signés contre TWIN est [−3,732 ; +2,772] points.

| Année | TWIN | 5 symboles signés | Borne basse BA 95 % | Oracle à deux choix, avec réponses |
|---|---:|---:|---:|---:|
| 2019 | 52,500 % | 51,937 % | 48,393 % | 61,077 % |
| 2020 | 56,652 % | 59,989 % | 57,033 % | 63,669 % |
| 2021 | 55,698 % | 56,500 % | 53,545 % | 62,531 % |

Le code retrouve exactement les BA, Brier et bascules 2020–21. En 2019 il **répare 32 jours mais en dégrade 33**. Même si la bonne prévision est disponible chez l'un ou l'autre assez souvent, choisir les bonnes bascules restera nécessaire. Un oracle supérieur à 60 % trois années de suite n’est pas une réplication prédictive, et les candidats ne sont pas indépendants au sens d'une validation confirmatoire. Pas de modification du seuil ni de sélection sur la réserve 2022–26 ; UTC vérifiée. [Protocole](PROTOCOL.md) · [compteurs](metrics.json) · `PYTHONPATH=. OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py`.
