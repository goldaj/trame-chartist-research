# VALID · La plus grande marge choisit trop de mauvaises bascules

| Règle autorisée à changer chaque jour | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Expert à marge maximale | 56,313 % | 52,785 % |
| Identité d'expert choisie avec la marge d'il y a 7 jours | 58,586 % | 53,579 % |
| Majorité | 57,229 % | 51,918 % |
| Oracle rétrospectif (réponses connues) | 65,753 % | 61,837 % |

En 2021 le maximum de marge répare 10 et dégrade 21 décisions. Il prend 45,42 % des réparations accessibles (masse par classe), mais en net détruit 50,91 % de ce plafond de gain. À ce seuil, confiance et pertinence de la bascule divergent : le Brier est pourtant meilleur que TWIN. IC95 % du delta de BA −6,379 à −0,415 point en 2021 ; en 2020 −3,372 à +2,863. Le témoin à sept jours devance la marge courante dans les deux années, sans gain robuste lui-même. Pas de calibration apprise ni de seuil réoptimisé.

[Protocole](PROTOCOL.md) fixé à `6d192a7dd1a86f942246bdb25bddb9e4dadec80a`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_ordinal_repair_cost/check.py ../20261215_d1_prefix_volume_anchor/check.py`. Mutation future et marge de signe opposé vérifiées, réserve intacte.