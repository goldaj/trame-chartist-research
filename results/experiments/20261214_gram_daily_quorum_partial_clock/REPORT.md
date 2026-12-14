# Quorum journalier : une absence n’est pas une abstention

Le signe du quorum 3 sur 4 est garanti **si et seulement si** trois votes du même signe ont déjà été observés. S’ils existent, aucune complétion de la quatrième fenêtre ne peut les annuler ; sinon la complétion des absences par de vraies abstentions suffit à montrer qu’on ne peut pas garantir d’émission.

Sur les 108 représentations synthétiques avec une fenêtre absente, 56 admettent un vote latent, 8 le garantissent et 52 l’excluent. Dans les 48 autres qui admettent sans garantir, le signe si émission reste connu, mais remplacer l’absence par zéro **ou** renormaliser le quorum en majorité des seuls présents ne dit pas la même chose. Par exemple (−1,−1,0,absent) peut donner zéro ou −1. Avec au moins deux absences, aucun signe n’est garanti. Les taux décrivent l’énumération, pas des probabilités du marché.

Le [pilote J+1](../20261214_d1_bitfinex_four_window_pilot/REPORT.md) garde son protocole sur les journées à quatre fenêtres. Un diagnostic futur distinct peut compter, sans labels, les jours à trois fenêtres dont les trois votes ont un même signe. Ne pas combler le quatrième, ni utiliser ce résultat pour gonfler rétrospectivement le score.

[Protocole](PROTOCOL.md) · [Code](gram_daily_quorum_partial_clock.py) · [Mesures](metrics.json).