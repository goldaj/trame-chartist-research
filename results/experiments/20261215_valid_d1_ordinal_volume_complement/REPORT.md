# VALID · Deux experts écrits différemment réparent en partie les mêmes erreurs

| Rejeu à J+1 | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,696 % | 55,838 % |
| Oracle TWIN + ordinal | 63,422 % | 59,931 % |
| Oracle TWIN + ancre quote | 62,803 % | 59,919 % |
| Oracle réunissant les trois | 65,753 % | 61,837 % |
| Nouvelles réparations grâce à l'ancre | 8 | 7 |
| Réparations communes ordinal et ancre | 13 | 8 |
| Nouvel apport observé, en points | 2,331 | 1,906 |
| Apport médian du témoin de rotation par classe | 5,222 | 3,800 |

Un arbitre qui connaît les réponses peut passer de 59,93 à 61,84 % en 2021 en changeant à chaque prévision. Il ne faut pas parler de 60 % atteint : les scores autonomes des deux experts sont 50,26 % et 52,16 % cette année-là, et le témoin montre qu'ils réparent bien moins de cas distincts qu'une rotation qui conserve leur capacité de correction par classe. Ces experts ont la même base de rendement et la même source; noms et métriques différents ne prouvent pas l'indépendance. Il reste 126/139 erreurs communes aux trois. Rotation à l'intérieur des erreurs de TWIN, pas un modèle et pas un test de p-valeur.

[Protocole](PROTOCOL.md) fixé à `48b6b6882ce51c425f884d6a5473be0777403d21`, [mesures](metrics.json), [code](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_ordinal_repair_cost/check.py ../20261215_d1_prefix_volume_anchor/check.py`. Empreintes des dépendances épinglées, poids vérifiés, fixture passée. Aucune réserve ouverte.