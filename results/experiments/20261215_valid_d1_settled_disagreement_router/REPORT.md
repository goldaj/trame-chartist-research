# VALID · La mémoire des désaccords réduit les dégâts, sans battre TWIN

| Sélection à chaque prévision | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Mémoire des désaccords, même côté que TWIN | 56,726 % | 55,192 % |
| Mémoire des désaccords, tous côtés | 56,490 % | 53,347 % |
| Vote des neuf experts | 54,573 % | 52,833 % |
| Oracle rétrospectif (réponses connues) | 77,052 % | 72,282 % |

La stratification évite des erreurs par rapport au vote, mais en 2021 ne fait que neuf réparations et onze nouvelles erreurs, soit −0,646 point vs TWIN (IC95 % −2,346 à +0,721). En 2020, +0,031 point (−2,127 à +3,528), seulement **0,15 % de la masse du gain de l’oracle converti en gain net**. Il ne suffit donc pas d'avoir la liberté de changer de branche ou de retenir les désaccords récents déjà connus. Sur ce menu, l'étape suivante doit apporter une information de sélection indépendante plutôt que rallonger la liste des variantes de volume.

[Protocole](PROTOCOL.md) fixé à `ab9574ccaa36a417f50417d4ef57dd20857d6ac6`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_previous_volume_clock/check.py ../20261215_d1_volume_clock_training_depth/check.py`. Fixture de règlement tardif et saut de jour, TRAIN jamais rejoué en historique de sélection, aucune réserve ouverte.