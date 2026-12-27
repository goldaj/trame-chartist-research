# Transfert horaire de l'alphabet Walsh

[Protocole](PROTOCOL.md) gelé au commit 9a86714857ab8d1c1a4e0ab769052e24b5f13146. TRAIN 8751 heures, 16 SHA, orthogonalité/inversion/préfixes PASS, 48/54 symboles légaux. 8 familles ajustées, 16 rejeux, même cible. BA en %.

| Fenêtre | N | LAST | BAG | HALF | ALT | CROSS | WALSH3 | PERM3 | WORD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 1455 | 54.903 | 51.316 | 54.903 | 54.903 | 54.903 | 54.685 | 54.122 | 54.117 |
| 2019NovDec | 1455 | 57.119 | 54.415 | 57.119 | 57.119 | 57.119 | 56.386 | 55.444 | 53.724 |

HALF/ALT/CROSS exactement LAST, zéro changement sur 2910 origines ; WALSH3 et PERM3 discordent sur 2108 tokens mais perdent face à LAST sur les deux fenêtres. La reconstruction exacte des signes avec les huit coefficients et l'orthogonalité ne permettent pas de conclure à un apport directionnel. [Agrégats](metrics.json), [code](run.py), pas CUT apparié, pas de réserve ni de promotion. Source native historique, aucun prix/cas/poids publié.
