# H+1 — La courbure PAXG change peu de décisions et n’améliore pas CUT

[Protocole avant calcul](PROTOCOL.md) · [Contrôle de la grille](PREFLIGHT.md) · [Code](run.py) · [Mesures](metrics.json)

| Bras, 4 416 heures de juillet–décembre 2021 | BA | BA sur les 4 352 heures communes | Brier |
|---|---:|---:|---:|
| CUT | **54,950 %** | **54,794 %** | 0,247815 |
| Marge CUT + rendement PAXG | 54,698 % | 54,543 % | 0,247612 |
| + courbure fraîche | 54,608 % | 54,452 % | 0,247609 |
| + courbure retardée de 24 h | 54,630 % | 54,474 % | **0,247576** |

Le résidu par rapport à la droite d’extrémités apporte **un seul bon retournement et cinq mauvais** de plus que l’armature à rendement seul (différence **−0,090 point**, IC descriptif apparié par semaine **[−0,181 ; +0,001]**). Il ne bat pas non plus son témoin retardé (−0,022 point, IC **[−0,317 ; +0,297]**). À même cible et aux mêmes dates, la différence de trajets documentée dans [WORLD-GOLD-PATH](../20261210_world_gold_path/REPORT.md) ne se traduit pas par une amélioration directionnelle avec ce lecteur. Le Brier légèrement meilleur ne remplace pas le score sur le sens, ni ne prouve la valeur de la courbure fraîche.

Les 16 ZIP correspondent aux empreintes ; cinq lignes incompatibles avec une heure exacte sont exclues [avant tout fit](PREFLIGHT.md), puis quatre bougies sans transactions ; aucun trou rempli. Toutes les corrections ont le même masque et 64 heures MONITOR retombent exactement sur CUT. TRAIN utile 7 023 heures, dernière clôture PAXG admise une heure avant l’origine ; ne pas assimiler PAXG à l’or spot. Deux relectures concordantes, aucune distribution de prix, de prévisions par cas ni accès à la réserve. Rejouer : `OPENBLAS_NUM_THREADS=1 python run.py ARCHIVE_LOCALE_CUT DOSSIER_PAXG_ZIP_ET_CHECKSUM`.
