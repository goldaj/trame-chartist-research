# H+1 · masses d'émission conditionnées par les mèches

**Le signe de l'asymétrie des mèches n'améliore pas le détecteur d'émissions dans cette expérience.** [Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/40c481807871b33c0a8a40066061cf4bff3b05a7/results/experiments/20261228_h1_wick_conditioned_emission_mass/PROTOCOL.md), [code](run.py), [agrégats](metrics.json). 16 SHA, 3 124 fixtures, 8 728 TRAIN /1 432+1 432 DEV. Deux exécutions identiques SHA-256 4cbbf207d862e7aaada3cd130dc2ce194ace4a300ac482443c1a2fa6d6fcb20e (fichier JSON local). 8/8 comparaisons BA et exactitude de LAST, pooled et oracle égales à l'expérience précédente. 20 évaluations causales dont 6 replays de référence, 2 oracles, aucun changement de cohortes ni d'échelle. 8 592 marginales par classe exactement conservées à tolérance numérique.

| Bras | Août–sept. | Nov.–déc. | Δ réponses nettes vs LAST |
|---|---:|---:|---:|
| LAST | 55,118 | 56,853 | 0 / 0 |
| POOL-TOP1 | 55,185 | 57,065 | 1 / 3 |
| POOL-EXCLUSIVE | 51,587 | 52,630 | -50 / -60 |
| WICK-TOP1 | 55,185 | 57,065 | 1 / 3 |
| WICK-EXCLUSIVE | 51,520 | 52,701 | -51 / -59 |
| LAGWICK-TOP1 | 55,185 | 57,065 | 1 / 3 |
| LAGWICK-EXCLUSIVE | 51,660 | 52,772 | -49 / -58 |
| BODY-TOP1 | 55,185 | 57,065 | 1 / 3 |
| BODY-EXCLUSIVE | 51,520 | 52,699 | -51 / -59 |
| WICK-DIRECT | 55,185 | 56,853 | 1 / 0 |
| ORACLE | 59,421 | 60,907 | 62 / 58 |

WICK-TOP1 fait exactement le même score que POOL-TOP1 sur les deux fenêtres (les décisions sont identiques d'après les bascules appariées: 0/0). En août–septembre, une sélection supplémentaire de type E correct (11/22 contre 10/21) ne change pas la direction. Le forçage exclusif sélectionne 794/815 cas, et WICK-EXCLUSIVE ne trouve que 117/106 vrais E contre 117/105 pour POOL. La mèche en retard obtient plus de réponses justes que la mèche fraîche sur le bras forcé, et les bornes comparatives restent négatives. WICK-DIRECT +1 puis 0 réponses nettes. Les 136/122 cas à vraie émission exclusive restent l'obstacle ; l'oracle 59,421/60,907 % connaît E suivant, il ne prédit rien.

La mèche apporte donc un champ qui varie indépendamment de la seule clôture au sens représentationnel, pas une preuve d'indépendance statistique ni un signal. Ce test ne condamne pas toute information de mèche ; il écarte le signe seul et un mélange fixe de distributions d'amplitude à cette granularité. Ne pas retuner le mélange sur ces fenêtres. Aucun résultat de réserve, aucune promotion.
