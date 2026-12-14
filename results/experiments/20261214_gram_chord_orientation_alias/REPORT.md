# GRAM · Le sens du recul se réduit à un signe de pente, pas sa date

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). 65 536 chemins et 327 680 comparaisons de préfixes. À chacun des **31 978 reculs**, savoir si le minimum ou le maximum recule est identique au signe de la moyenne des gestes précédents moins le dernier geste. La raison est celle du [test horaire](../20261214_h1_chord_relocation/REPORT.md) : quand la corde se redresse, elle rabaisse davantage les anciens points tardifs, donc seul le maximum peut reculer ; si elle s’aplatit, seul le minimum peut reculer.

- **La forme sert au découpage, pas à ce bit directionnel.** 287 290 / 319 268 changements de pente n’occasionnent aucun recul, soit 89,99 %. Le témoin scalaire émettrait dans 65 526 mots, la grammaire dans seulement 26 220.
- Sur les 26 220 mots où la grammaire émet, le scalaire commence au même front 3 744 fois et plus tôt 22 476 fois. Une suite de sept −2 suivie de −1 suffit à changer la pente sans recul.
- Pour poursuivre cette famille, comparer les **mêmes champs scalaires à la même cadence**, en faisant varier seulement la frontière. Ne pas attribuer une information supplémentaire au bit directionnel à frontière identique. Symétrie et préfixe vérifiés, aucun marché évalué.

Rejeu `python check.py`.
