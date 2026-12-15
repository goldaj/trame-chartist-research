# H+1 · Aucun groupe de désaccords CENSOR ne justifie une bascule stable

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Les 14 cellules (sept masques × signe CUT) ont le minimum de 128 exemples TRAIN, mais **aucune** n’atteint le risque pondéré ≥55 % qui déclencherait une bascule. CUT reste à **56,830 %** sur 2020 et **53,807 %** sur 2021, 8 760 heures chaque année.

- **Même connaître les résultats ne suffit presque pas si la décision est fixe par masque global.** Inverser toutes les heures d’un masque parmi les sept perd dans les sept cas en 2020. En 2021, seuls deux masques gagnent très légèrement (+0,02443 et +0,00032 point). Un choix *a posteriori* de ces deux masques seuls, sans distinguer le signe CUT, plafonne donc à **53,832 %** sur ce lot. Ce n’est ni le plafond des cellules signées ni une prévision.
- **L’oracle libre reste plus haut.** Si l’on sait exactement quelle heure corriger, le plafond est 74,037 % / 70,655 %. Exemple en 2021 : 335 bonnes corrections possibles lorsque les trois versions sont opposées à CUT, mais suivre ce vote systématiquement crée 359 erreurs sur ces mêmes heures.
- La table gelée n’ayant rien changé, le placebo de bascules a le même score par construction. Il faut une information **à l’intérieur** des masques qui identifie les erreurs, pas un vote plus unanime ou une autre règle post-hoc.

Rejeu `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py CUT_NPZ CENSOR_NPZ`. Hashes, alignements et réserve contrôlés ; pas de prix ou prévision individuelle.
