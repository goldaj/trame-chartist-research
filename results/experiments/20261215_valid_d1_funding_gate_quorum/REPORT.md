# VALID · Le funding filtre des erreurs, mais aussi des réparations

| Routeur J+1 | BA 2021 | Réparations / dégradations vs TWIN |
|---|---:|---:|
| TWIN | 55,838 % | 0 / 0 |
| Vote des neuf | 52,833 % | 9 / 20 |
| Vote limité aux jours où la surprise de funding existe et est non nulle | 52,576 % | 3 / 15 |
| Vote si signe de surprise compatible | 53,945 % | 2 / 9 |
| Même filtre avec identité de surprise de sept jours plus tôt | 54,470 % | 2 / 7 |

Le filtre conserve seulement deux réparations, et son IC95 % de gain vs TWIN est négatif (−3,848 à −0,322 point). Même un oracle ne pourrait atteindre que **56,400 %** s'il respectait ces activations. En utilisant la surprise comme règle de choix et non comme expert, on obtient moins de dégradations, mais on se prive d'une large part des corrections. Le témoin à sept jours devant le filtre actuel ne confirme pas une information exploitable. Le vote sous-jacent est fixé; ce plafond restreint ne se compare pas directement à l'oracle des neuf pouvant sélectionner un expert différent.

[Protocole](PROTOCOL.md) fixé à `b816b105092d2d454620c40d2834d03e97dff723`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_previous_volume_clock/check.py ../20261215_d1_volume_clock_training_depth/check.py DOSSIER_ETHUSDT_FUNDING ../20261215_d1_eth_funding_innovation/check.py`. Horloges appariées, fixture du décalage et repli passés. Réserve fermée.