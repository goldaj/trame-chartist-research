# À J+1, l’écho ordonné des blocs de 3 h dégrade la prédiction

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| TWIN | 56,696 % | 55,838 % | 55,838 % |
| Pont strict | 54,925 % | **51,453 %** | 50,634 % |
| Net au même front | 55,899 % | 52,283 % | 48,925 % |
| Anagramme | 57,167 % | 53,359 % | 54,715 % |
| Lettre finale du bigramme | 55,397 % | 52,003 % | 48,692 % |
| Huit pas sans découpage | 56,460 % | 55,838 % | 51,906 % |

Origines communes : 366 jours en 2020 et 364 en 2021 (365 et 361 couvertes par des fenêtres complètes). TRAIN 1 088 / 364 fenêtres. Le pont strict ferme 270 fois en 2021 contre 305 pour l’anagramme. TRAIN long, il corrige **7** décisions mais en dégrade **23** sur 2021 ; la borne basse du delta est **−6,723 points**. L’anagramme, légèrement meilleur que TWIN en 2020 avec intervalle incluant zéro, ne transfère pas. Comparer les signes à même instant de fermeture ne sauve ni l’aire de pont ni le déplacement net. Aucun candidat promu.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 TWIN_NPZ`. Inputs vérifiés et antérieurs à 2022, aucune donnée par origine ni réserve ouverte.