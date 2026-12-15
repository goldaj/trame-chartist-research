# VALID · Le funding ajoute une seule correction propre au menu quotidien

| Oracle qui connaît déjà les réponses | S1 2021 (181 j) | S2 2021 (183 j) |
|---|---:|---:|
| Neuf experts d'horloge de volume + TWIN | 72,375 % | 72,237 % |
| + bras retours BTC sans funding | 72,375 % | 72,763 % |
| + bras surprise de funding ETH | 72,930 % | 72,763 % |
| + bras de funding retardé | 72,375 % | 72,763 % |

Le funding donne une correction qui n'était offerte ni par les neuf, ni par les retours seuls au premier semestre (+0,556 point de potentiel). Au second, son seul apport supplémentaire sur les neuf pouvait déjà être réalisé par les retours seuls. Le bras funding, pris tel quel, dégrade 22 et 12 décisions de TWIN (compte `new_flip_harms` rapporté à TWIN, pas des dommages tous uniques au sein du menu). Aucune validation d’un routeur; 2021 seule est chronologiquement commune, puisque le modèle de funding s'entraîne sur 2020.

[Protocole](PROTOCOL.md) fixé à `4c4aeced6cdadbb6af7efd2281012eefda489ced`, [mesures](metrics.json), [code et dépendances épinglées](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_previous_volume_clock/check.py ../20261215_d1_volume_clock_training_depth/check.py DOSSIER_ETHUSDT_FUNDING ../20261215_d1_eth_funding_innovation/check.py`. Fixture de recouvrement/repli et égalité exacte temps/cibles/seuils vérifiées. Aucune réserve ouverte.