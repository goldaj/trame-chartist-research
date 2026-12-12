# Suivre le passage du stress, plutôt que son leader du jour

[Protocole](PROTOCOL.md) · [Code](check.py) · [Préfixe Cboe](../20261212_world_spx_gold_wti_iv_breadth/REPORT.md). S&P 500, or GLD et pétrole USO/WTI. Dans le candidat, la volatilité d'un marché baisse pendant qu'un autre prend la tête ; trois leaders distincts ferment une phrase. Rien n'est ajouté durant les jours sans séance.

| Règle | Fermetures | Durée médiane (séances) | Fermetures communes au candidat |
|---|---:|---:|---:|
| Relais strict sur baisse du sortant | 48 | 3 | 48 |
| Changement de leader sans baisse exigée | 92 | 3 | 40 |
| Trois leaders en trois séances glissantes | 113 | 3 | 37 |

1 247 séances évaluées, sept amorces ou ruptures de continuité. Même durée médiane, mais moins de fermetures ; les cas non synchrones ne sont pas un gain de prévision. Il faudrait tester la concurrence avec un modèle qui voit la majorité des sauts au même instant sans imposer de chaîne. La sortie ne signifie pas migration de capitaux ni volatilité du Brent natif. Aucun label, score, prix détaillé ou modification de compte.

Rejeu : `python results/experiments/20261212_gram_three_market_risk_relay/check.py PRÉFIXE_CBOE`.