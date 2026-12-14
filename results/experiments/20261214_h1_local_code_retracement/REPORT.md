# H+1 : retracement local contre horloge à cadence comparable

8538 heures WARM et 8558/8759 heures MONITOR couvertes, repli CUT ailleurs. Longueur des fragments clos WARM : **12.00 h** en moyenne ; témoin fixe à 12 h (le nom `fixed24` est hérité du rejeu, la période utilisée est celle-ci). En 2021, 699 coupes locales sur support, 717 coupes fixes. Les frontières sont identiques quand on inverse le signe du coût sur les séquences de rejeu ; l’état signé est inversé.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) |
|---|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 |
| rolling | 53.618 % | 76 / 92 | 0.24823 | -0.48 |
| dynamic | 53.539 % | 105 / 128 | 0.24835 | -0.69 |
| fixed24 | 53.597 % | 97 / 115 | 0.24824 | -0.54 |

La fréquence moyenne du témoin est calée sur TRAIN, pas le masque. Il n’existe pas de validation sur une période indépendante de cette campagne. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
