# D1 · Uniformiser le tick PAXG ne rétablit pas un signal BTC

| Bras | Avant changement (238 j) | Après (125 j) | 2021 complet (364 j) |
|---|---:|---:|---:|
| TWIN | 55,151 % | 56,810 % | 55,838 % |
| Retours BTC sans PAXG | 48,664 % | 51,984 % | 49,940 % |
| PAXG natif | 48,297 % | 50,371 % | 49,133 % |
| PAXG uniformisé à 1 USDT | 47,866 % | 51,165 % | 49,121 % |
| PAXG uniformisé, décalé d'un jour | 48,728 % | 47,184 % | 48,327 % |

Avant, les 228 fenêtres qualifiées ont au moins une des cinq clôtures modifiée par la quantification; après, aucune des 121 fenêtres n'est modifiée. Les prédictions diffèrent encore parce que l'apprentissage a changé de représentation. Sur l'année, la vue uniforme ne bat ni la vue native ni le BTC seul. Petit TRAIN (112 jours fin 2020) : elle ne démontre ni l'absence de signal de l'or, ni l'équivalence à une cotation d'or physique. La fenêtre qui chevauche le changement est dans le score annuel avec les règles de repli ordinaires, mais pas dans la ventilation avant/après de la fenêtre courante.

[Protocole](PROTOCOL.md) fixé à `6a79381a44fee331b71966f263ee6dca28458c8e`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_BTC_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py DOSSIER_PAXG_H1`. Précontrôle UTC, coupure avant cible et mutation tardive passés, réserve intacte.