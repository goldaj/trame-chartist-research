# VALID : le menu horaire de trois familles ne peut pas atteindre 60 %

| Lot, TRAIN 2017–19 | Cas | CUT | Heures modifiables | Erreurs réparables | Plafond maximal | Placebo (gain médian) |
|---|---:|---:|---:|---:|---:|---:|
| 2020 | 8 760 | 56,819 % | 285 | 135 | 58,358 % | +1,399 pt |
| 2021 | 8 759 | 53,813 % | 298 | 126 | 55,248 % | +1,571 pt |

Un arbitre qui connaît les réponses ne gagne ici que **+1,539** puis **+1,435 point**. 2020 dépasse le placebo médian mais reste juste sous son 95e percentile (+1,549), puis 2021 passe sous la médiane (+1,571). Sur 3 918 erreurs communes en 2021, aucune combinaison de ces bras ne peut choisir le bon signe. Corrections exclusives dans l’ordre mèche, mot actif, phase : 95/4/10 en 2020 et 74/3/26 en 2021. Aucun bras opposé systématique : 235, 65 et 82 bascules seulement sur 8 759 heures en 2021. Le menu est trop étroit ; ne pas consacrer de nouveau fit à son routeur en espérant 60 %.

Rejouer `python check.py <mèches> <mot actif> <phase UTC> <Kraken XBT/USD H1 pré-2022> <sorties gelées CUT>`, avec les scripts [mèches](../20261214_h1_wick_tradecount_chord/check.py), [mot actif](../20261214_h1_active_run_word/check.py) et [phase UTC](../20261214_h1_weekly_phase_calibration/check.py) inchangés. Témoin par mois, décision CUT et couverture Kraken, 4 096 tirages seed 16. Ce n'est pas une nouvelle prévision et la réserve reste fermée.