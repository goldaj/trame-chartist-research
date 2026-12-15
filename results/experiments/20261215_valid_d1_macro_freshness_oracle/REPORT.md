# VALID · Éviter les répétitions macro ne répare pas les bascules à J+1

| Interaction taux réel–VIX | BA réelle 2019 / 2020 | Oracle rétrospectif 2019 / 2020 |
|---|---:|---:|
| Toutes origines | 52,305 / 50,591 % | 67,211 / 77,215 % |
| Première origine portant la date de source | 52,021 / 50,839 % | 61,609 / 67,073 % |
| Répétitions uniquement | 52,502 / 56,448 % | 57,819 / 66,837 % |
| TWIN | 52,218 / 56,696 % | — |

En 2020, premières origines : 44 réparations et 50 dégradations ; répétitions : 43 et 32. Malgré le meilleur ratio brut des répétitions, leur règle de bascule demeure sous TWIN et n'est pas répliquée comme correction significative. Une première observation selon ce test (251 origines en 2020) signifie première utilisation avec un retard fixé de sept jours, pas première publication observée. L’oracle sans restriction peut exploiter des journées où le même chiffre est répété ; cela ne multiplie pas le nombre de nouveaux événements macro.

[Protocole](PROTOCOL.md) fixé à `7419f0e2d91b11f9290889f3e4b30c1206a32c35`, [mesures par source](metrics.json), [code et empreinte](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py TIPS_2010_2020_CSV VIX_CSV TWIN_NPZ ../20261215_d1_tips_vix_joint_state/check.py`. Fixture contributions et dates uniques passée, aucune réserve ouverte.