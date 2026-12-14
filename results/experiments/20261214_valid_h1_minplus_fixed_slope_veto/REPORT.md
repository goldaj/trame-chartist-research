# VALID · Le veto du consensus ajoute une erreur à pente fixe

Sur les **8 760 heures 2021**, rétablir CUT uniquement aux **103 heures que le consensus refuse**, sans modifier la pente du témoin cumul, change une seule direction et la rend incorrecte. L'équilibrée passe de **53,473 % à 53,462 %**. Le Brier baisse de 0,24811737 à 0,24811414. Élément d'attribution : recalculer la pente du consensus sur le même TRAIN 2020 déplace ensuite **4 468 probabilités**, mais n'altère aucune direction et ne change le Brier que d'environ **0,000000015**.

Le score directionnel défavorable du [pilote](../20261214_h1_minplus_consensus_first_market/REPORT.md) est donc attribuable à une décision retirée par le veto, pas à l'ajustement différent de la pente. L'effet est minuscule et ne permet pas de conclure à un effet durable. Le repère CUT reste supérieur sur le lot (53,807 %). Ne pas réoptimiser la règle sur ces mêmes dates.

Rejeu causal, cohortes et empreintes inchangées ; aucune date individuelle, aucun prix, aucun accès à la réserve ni interaction marché. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
