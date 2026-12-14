# H+1 : coupure de compression comparée au même chemin de coûts

8538 heures WARM et 8558/8759 heures MONITOR couvertes. Le code à coupure dynamique émet 0 puis 0 coupes sur ces supports ; le reset 24 heures 360 puis 360. La comparaison égalise les heures notées et l’entrée brute, pas la cadence des coupures. Les corrections peuvent être choisies à chaque heure à partir de l’état éligible : aucune attente imposée entre changements du modèle.

| Bras | Précision équilibrée | Corrections / erreurs ajoutées | Brier | Borne à 5 % du gain (points) | Champs non constants en train |
|---|---:|---:|---:|---:|---:|
| CUT | 53.813 % | 0 / 0 | 0.24822 | 0.00 | 0/0 |
| rolling | 53.618 % | 76 / 92 | 0.24823 | -0.48 | 6/6 |
| dynamic | 53.428 % | 160 / 195 | 0.24844 | -0.78 | 8/10 |
| fixed24 | 53.402 % | 103 / 138 | 0.24826 | -0.74 | 10/10 |

**Aucune coupe dynamique ne tombe sur une origine admissible.** Les 53,428 % décrivent uniquement l'état du fragment ouvert, pas la qualité de coupes réalisées. La dérive cumulative peut rendre cette grammaire inopérante, même si sa fixture coupe souvent. Pour la suite, tester un témoin recentré sur TRAIN avant tout nouveau score.

La neutralité ajoutait un coût nul, pas une certitude de prix stable ; les archives ont été vérifiées et aucune valeur n’est interpolée. Les champs constants du TRAIN ont été retirés avant toute division par leur écart-type ; aucun filtrage par résultat MONITOR. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Métriques et empreintes](metrics.json). Réserve fermée.
