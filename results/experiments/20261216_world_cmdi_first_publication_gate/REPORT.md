# WORLD — CMDI : l’historique calculé n’était pas un signal publié en temps réel

Le **Corporate Bond Market Distress Index** de la Fed de New York est un indicateur différent de l’activité CFE : il combine le marché primaire, dont les émissions, et le marché secondaire, dont les transactions et la liquidité. Mais il ne peut pas être ajouté tel quel au backtest BTC pré-2022.

| Événement attesté | Ce qu’on peut en déduire |
|---|---|
| Janvier 2021 : [présentation initiale Staff Report 957](https://www.newyorkfed.org/research/staff_reports/sr957.html) | Le rapport aujourd’hui récupérable est révisé en septembre 2024. Sans version d’époque, ni chiffres ni date exacte du premier PDF ne sont certifiés. |
| 22 février 2021 : [article de recherche NY Fed](https://libertystreeteconomics.newyorkfed.org/2021/02/measuring-the-forest-through-the-trees-the-corporate-bond-market-distress-index/) | Des indications qualitatives existent sur le stress du printemps 2020, publiées après les faits. L’article indique un passage au-dessus du 90e percentile à la semaine du 21 mars 2020. Ce n’est pas une observation publiée le 21 mars 2020. |
| 29 juin 2022 : [première publication mensuelle régulière](https://www.newyorkfed.org/newsevents/news/research/2022/20220629) | La série historique actuelle n’est pas un flux hebdomadaire point-in-time pour 2017–21. Fréquence de calcul et cadence de publication sont deux choses distinctes. |

**Décision : exclure la série numérique actuelle du backtest pré-2022.** On peut garder le concept comme inspiration pour un token de crédit calculé à partir de séries effectivement disponibles à l’époque. La [NY Fed publie le FR2004](https://www.newyorkfed.org/markets/counterparties/primary-dealers-statistics) de la semaine précédente le jeudi vers 16 h 15 ; c’est une alternative partielle pour l’inventaire et l’activité des dealers, pas une reconstruction du CMDI. Les audits de calendrier FR2004 sont déjà distincts, et l’heure annoncée ne certifie pas tous les jours fériés ni les révisions passées.

Vérification de provenance uniquement. Aucune valeur de la série CMDI actuelle téléchargée, aucun score ou réserve ouverte.
