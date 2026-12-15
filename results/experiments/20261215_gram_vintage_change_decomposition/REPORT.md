# GRAM — Séparer l’évolution mesurée de la révision

Si A est la dernière valeur connue, B la même période révisée et C la période suivante, **C−A = (C−B) + (B−A)**. La première différence est ce que découvre l’observateur en comparant ses deux éditions ; C−B est la variation des périodes selon le nouveau millésime ; B−A est la révision. Elles deviennent disponibles ensemble seulement si les trois chiffres sont publiés ou attestés.

Sur 125 configurations fictives, les deux premiers signes divergent **60 fois**, dont **20 inversions strictes** et 40 désaccords où l'un des deux est nul. Si B manque, sur les 25 couples A/C testés aucun signe de C−B n’est entièrement déterminé sur l'alphabet, alors que C−A donnerait 20 signes non nuls. Rien n’interdit de conserver C−A, mais il faut le coder comme **nouvelle information inter-édition**, pas comme mouvement économique de période.

Ce masque sert au futur [test des éditions NFCI](../20261215_world_nfci_three_2020_vintages/REPORT.md) et à tout token hebdomadaire révisé. Ne jamais imputer B=A pour combler les révisions absentes. Aucune valeur économique ni prévision BTC. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
