# VALID H+1 — Partager l’information entre âges déclenche des bascules, mais ne les fiabilise pas

Même menu compact, apprentissage 2020, **8 760 heures** de test 2021 (4 204 désaccords). La règle combine sens de CUT, nombre de votes opposés et éventuellement âge du désaccord, sans choisir d’heure après avoir vu sa réponse. CUT seul : **53,81 %** de précision équilibrée.

| Règle figée | AUC sur désaccords | Bascules au test | Corrections / dégradations | Précision équilibrée |
|---|---:|---:|---:|---:|
| Votes seuls, seuil 0,50 | 0,496 | 0 | 0 / 0 | 53,81 % |
| Votes + âge, seuil 0,50 | 0,504 | 43 | 16 / 27 | 53,67 % |
| Votes + âge, seuil de couverture TRAIN | 0,504 | 790 | 374 / 416 | 53,27 % |

Le seuil de stress cible un rang de 5 % en TRAIN, pas un quota en test. Sans âge, le score discret est à égalité au rang fixé et ne déclenche aucune bascule avec l’inégalité stricte. Avec âge, le seuil fait basculer 421 heures en 2020, puis 790 en 2021. Même un oracle choisissant rétrospectivement uniquement les bonnes réparations dans ces 790 heures resterait à **58,05 %**. Le score causal perd 0,54 point (IC95 % par mois [−1,20 ; +0,002]) ; pas de gain établi avec le seuil 0,50 non plus.

Le lissage rétablit une couverture mais pas un classement utile. Il n’apporte pas une raison de retenir l’âge seul pour décider quand changer d’expert. Aucun test de réserve ni de rentabilité. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Panel](../20261215_valid_h1_cross_family_oracle/REPORT.md).
