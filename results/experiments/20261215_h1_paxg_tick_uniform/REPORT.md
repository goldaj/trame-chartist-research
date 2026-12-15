# H+1 · L’apport PAXG reste indiscernable après harmonisation du tick

| Bras | Avant (5 696 h) | Après (3 058 h) | 2021 complet (8 759 h) |
|---|---:|---:|---:|
| CUT local | 52,763 % | 55,732 % | 53,813 % |
| Retours BTC seuls | 52,654 % | 55,670 % | 53,706 % |
| PAXG natif | 52,765 % | 55,637 % | 53,766 % |
| PAXG en grille de 1 USDT | 52,713 % | 55,669 % | 53,743 % |
| PAXG uniformisé retardé | 52,690 % | 55,640 % | 53,716 % |

Toutes les fenêtres qualifiées avant le changement (5 612) ont au moins une des sept clôtures modifiée par l'arrondi ; après le changement, seulement 8/3 027. Malgré cette forte modification de représentation avant la rupture, les deux manières de lire PAXG donnent un BA très proche. IC95 % du delta annuel uniforme −0,367 à +0,236 point vs CUT. Cinq fenêtres partiellement couvertes par les deux régimes sont évaluées en annuel, mais non classées avant/après. Pas de valeur extrapolée avant cotation, pas de conclusion appliquée à l'or physique.

[Protocole](PROTOCOL.md) fixé à `76bc510cf4b4dca644ec9dc91b720ef3710f6d35`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_BTC_1H CUT_NPZ DOSSIER_PAXG_H1`. 2 865 origines TRAIN et 8 644 fenêtres éligibles, CUT ailleurs; mutation future et trou vérifiés. Aucune réserve ouverte.