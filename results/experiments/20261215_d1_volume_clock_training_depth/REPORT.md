# D1 · Deux ans d’apprentissage n’améliorent pas l’horloge de volume de façon stable

| Apprentissage | Logistique 2020 / 2021 | 20 arbres 2020 / 2021 | 80 arbres 2020 / 2021 |
|---|---:|---:|---:|
| 2018 (345 cas) | 52,48 / 54,23 % | 53,36 / 54,78 % | 54,22 / 49,30 % |
| 2019 (352 cas) | 57,11 / 53,04 % | 55,75 / 51,33 % | 54,34 / 51,24 % |
| 2018–19 (698 cas) | 54,51 / 55,58 % | 55,43 / 53,08 % | 54,93 / 51,97 % |
| TWIN local | 56,70 / 55,84 % | — | — |

Ajouter 2018 améliore la logistique de 2,54 points en 2021, mais elle reste sous TWIN et perd 2,59 points en 2020. À historique long fixe, passer de 20 à 80 arbres baisse les deux points et coûte environ 2,5 fois plus de CPU de fit+prévision dans ce microtest (0,0074 → 0,0187 s). Pas de conclusion sur des historiques de bien plus longue durée ou des modèles neuronaux. Les 3 origines supplémentaires de 2019 vs le pilote ont désormais leurs entrées de fin 2018 ; les entrées sont toujours antérieures à l’origine et à la coupure de la cible. La fenêtre groupée accepte aussi la cible chevauchant la frontière entre ses deux années internes. Comparaison MONITOR inchangée sur 366/364 cas, repli TWIN.

[Protocole](PROTOCOL.md) fixé à `e5431cede50bb6230c10b85a900cb275bf901657`, [mesures, IC et durées](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_previous_volume_clock/check.py`. Précontrôle UTC et fixtures passés, réserve intacte.