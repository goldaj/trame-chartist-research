# J+1 : le gain brut ne concerne que les non-hausses

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). Même semestre complet (183 jours) et mêmes gels que l’[audit de couverture](../20261212_valid_erasure_full_cohort_fallback/REPORT.md). Aucun choix d’exclusions pour promouvoir le candidat.

- **Non-hausses** : 6 corrections, 2 dégradations sur 88 cas, soit +4,545 points de rappel. **Hausses** : 3 corrections, 3 dégradations, rappel inchangé. Le +2,273 points de précision équilibrée provient entièrement de la première classe.
- Retirer tour à tour chacun des six mois laisse un gain brut entre **+0,694 et +3,521 points**, positif dans chaque cas mais pas statistiquement confirmé. Le score reste **sous 60 % pour les six retraits** (54,06–59,21 %).
- **Décembre représente 3 des 4 corrections nettes**. Août et septembre perdent chacun une décision nette, alors que juillet n’est pas couvert. Les dates ont des effets différents ; ne pas estimer une loi stable sur six mois.

Cette analyse ne préconise pas de limiter la règle aux non-hausses ou à décembre : ce serait utiliser les résultats pour réoptimiser. Conserver le candidat gelé et contrôler les deux rappels séparément sur un autre lot. Depuis les historiques, mêmes [dépendances et gels](../20261212_valid_erasure_full_cohort_fallback/REPORT.md), lancer le script avec les deux gels. Aucun poids, cas, réserve ni prévision publique.