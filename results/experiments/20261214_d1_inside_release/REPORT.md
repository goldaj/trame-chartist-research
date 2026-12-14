# Sorties d’heures emboîtées : pas d’amélioration J+1

| Bras | TRAIN 2017–19 → 2020 | TRAIN 2017–19 → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| TWIN | 56,696 % | 55,838 % | 55,838 % |
| Sorties signées | 56,166 % | 53,310 % | 52,664 % |
| Somme par paires | 56,077 % | 54,177 % | 52,456 % |
| Corps aux mêmes bornes | 55,752 % | 55,570 % | 53,776 % |
| Compte sans signe | 55,663 % | 55,289 % | 54,727 % |

Origines UTC : 366 jours en 2020 (365 fenêtres complètes), 364 en 2021 (361 complètes). TRAIN 1 088 et 364 jours. Avec TRAIN long et test 2021, sorties et corps aux mêmes bornes changent leur réponse l’un par rapport à l’autre 30 fois ; les sorties réparent 10 erreurs mais en ajoutent 19 face à TWIN (borne basse à 95 % du delta **−5,172 points**). La différence n’est donc pas un gain prédictif. Le signe du déplacement de la clôture intérieure à la clôture extérieure est identique à la direction de sortie (assertion), pas une confirmation indépendante.

[Protocole](PROTOCOL.md) · [Précision avant calcul](PREFIT.md) · [Rejeu](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 TWIN_NPZ`. Inputs vérifiés par empreinte, aucune réserve utilisée.