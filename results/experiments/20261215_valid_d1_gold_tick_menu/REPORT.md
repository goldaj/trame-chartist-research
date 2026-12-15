# VALID · Deux résolutions PAXG, presque la même décision BTC

| Oracle rétrospectif J+1 (2021 complet) | BA | Réparations ajoutées au menu initial |
|---|---:|---:|
| Neuf experts volume + TWIN | 72,282 % | — |
| + retours BTC simples sans PAXG | 73,907 % | 6 |
| + PAXG natif | 74,456 % | 8 |
| + PAXG uniformisé | 74,456 % | 8 |
| + PAXG uniformisé retardé | 74,200 % | 7 |

Au-delà du menu plus retours simples, le bloc PAXG natif ou uniformisé n'offre que **deux** réparations supplémentaires chacun (+0,550 point), et le témoin retardé en offre trois. Les deux résolutions ne diffèrent que sur deux prévisions, une avant et une après le changement de tick; aucune de ces deux différences n'étend le menu plus retours. Avec réponses connues le choix de résolution ne crée donc pas de gain supplémentaire sur ce lot. Ce n'est pas une négation des effets de la grille sur les petites variations du PAXG lui-même. Le fundus explicatif reste limité à ce modèle et à ces 364 dates.

[Protocole](PROTOCOL.md) fixé à `5f1b4445812bbe11150e2647a8c2379447fed7f9`, [mesures](metrics.json), [code et empreintes](check.py). Rejeu : `OPENBLAS_NUM_THREADS=1 python check.py DOSSIER_BINANCE_1H TWIN_NPZ ../20261215_h1_trade_size_regime/check.py ../20261215_d1_previous_volume_clock/check.py ../20261215_d1_volume_clock_training_depth/check.py DOSSIER_PAXG_H1 ../20261215_d1_paxg_tick_uniform/check.py`. Égalité temps/cibles/seuils et repli vérifiés. Aucune réserve ni proposition de décision de trading.