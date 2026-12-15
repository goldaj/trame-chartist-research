# H+1 · Doubler l’historique M1 et ajouter des arbres ne bat pas CUT sur les deux années

| TRAIN | Logistique 2020 / 2021 | 20 arbres 2020 / 2021 | 80 arbres 2020 / 2021 |
|---|---:|---:|---:|
| 2018 (8 752 h) | 56,72 / 53,60 % | 56,69 / 53,98 % | 56,56 / 53,94 % |
| 2019 (8 759 h) | 56,88 / 53,84 % | 56,69 / 53,78 % | 56,34 / 53,85 % |
| 2018–19 (17 512 h) | 56,76 / 53,79 % | 56,74 / 53,86 % | 56,49 / 54,04 % |
| CUT local | 56,82 / 53,81 % | — | — |

Avec 2018–19, passer de 20 à 80 arbres gagne 0,18 point en 2021 mais perd 0,26 point en 2020. Aucune variante ne bat de manière établie CUT les deux années. Sur le train long, les arbres 80 coûtent environ 2,7 fois plus de CPU de fit+prévision que 20 ; pas d'extrapolation à d'autres classes de modèles. Le début 2019 retrouve sept origines grâce aux bougies de fin 2018; l'origine chevauchant deux années internes demeure admissible au modèle groupé. Même ensemble de 17 519 heures évaluées pour chaque bras.

[Protocole](PROTOCOL.md) fixé à `30811ae87434ee7ceca40f419eb674ec3dfdeecc`, [mesures, IC et durées](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BITSTAMP CUT_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_h1_volume_budget_carry/check.py`. Normalisation explicite de la fin de fichier pour vérifier le lecteur, fixtures causalité et conservation passées, aucune période réservée ouverte.