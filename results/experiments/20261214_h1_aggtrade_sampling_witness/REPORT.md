# H1 — les 62,12 % du pilote sont déjà ceux de la référence sur certains jeudis

Le [lot Binance](../20261214_h1_aggtrade_fragmentation_contrast/REPORT.md) contient douze dates, toutes des **jeudis**, une par mois en 2019. Sur ces 288 origines CUT seul atteint **62,121 %**. Le témoin sans flux choisit d'autres jeudis des mêmes mois : sur 4 096 tirages, CUT seul a une médiane à **59,555 %**, bande descriptive **[55,281 ; 63,449] %**. **470/4 096 (11,47 %)** égalent ou dépassent le score local du pilote. CUT sur l'année 2019 entière : **57,282 %**, contexte non apparié.

C'est un contrôle de composition, pas une p-valeur ni une explication causale de l'effet « jeudi ». Sur la cohorte restreinte, le score au-dessus de 60 % existait sans la source testée. La date d'extraction doit donc être conservée dans chaque comparatif, et le gain mesuré avec repli sur toute la référence pertinente. Aucun nouveau fit, accès à la réserve ni relevé par cas.

Reproduction : `python h1_aggtrade_sampling_witness.py <metrics du pilote> <sorties gelées de CUT>`.
