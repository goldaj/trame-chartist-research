# VALID · Le résumé ETH et BTC reste légèrement améliorable, sans gain robuste attesté

Le [résumé simple ETH/USD et BTC/USD](../20261215_d1_ethusd_bitstamp_signed_area/REPORT.md) a été rejoué sans modifier les décisions 2020/21. Aux **365 jours 2019**, il fait **52,563 % face à 52,500 % TWIN**, et son IC95 d’écart [−4,398 ; +4,472] points ne soutient pas une hausse comparable aux deux années suivantes. L’aire orientée fait 50,868 % sur 2019 et n’ajoute pas de preuve.

| Périmètre exploratoire | TWIN | Résumé simple | Écart, IC95 apparié stratifié | Réparées / dégradées | Brier TWIN → résumé |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2020–21, 731 jours | 56,317 % | 57,978 % | +1,661 pt [−0,720 ; +3,930] | 70 / 64 | 0,24658 → 0,24358 |
| 2019–21, 1 096 jours | 55,103 % | 56,373 % | +1,269 pt [−0,897 ; +3,659] | 116 / 112 | 0,24749 → 0,24495 |

La précision équilibrée est recalculée sur le lot complet, pas une moyenne des pourcentages annuels. Elle peut monter même avec deux erreurs brutes supplémentaires en 2019 parce que les classes sont équipondérées. Le Brier est plus faible sur le lot agrégé, mais le gain binaire demeure modeste et incertain. À garder comme **comparateur frugal** avant une éventuelle nouvelle expérimentation, pas comme hausse confirmée ni preuve que l’aire conjointe apporte de la valeur.

Rejouer au checkout avec `PYTHONPATH=. python check.py <pilote aire D1> <squelette D1> <pilote aire H1> <dossier ETH/USD Bitstamp>`. Aucun accès à la réserve ni données individuelles exportées.