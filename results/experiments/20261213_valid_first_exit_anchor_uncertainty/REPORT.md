# Première sortie : incertitude sur le dernier prix

Sur les 287 fenêtres du [pilote GRAM](../20261213_gram_first_exit_real_clock/REPORT.md), la dernière milliseconde de la fenêtre précédente porte plusieurs prix possibles dans **26 cas (9,06 %)**. Au maximum trois prix, écart extrême inférieur à 0,821 point de base. On retire ici l'ordre par identifiant sur l’ancre, mais on conserve les prix exacts et l’ordre entre millisecondes.

| Seuil | À 1 ms : premier paquet variable | À 1 ms : côté ambigu, fixe → libéré | À 60 s : côté ambigu, fixe → libéré |
|---:|---:|---:|---:|
| 1 pb | 3 | 0 → 1 | 116 → 116 |
| 5 pb | 2 | 0 → 0 | 14 → 14 |
| 10 pb | 0 | 0 → 0 | 5 → 5 |
| 20 pb | 0 | 0 → 0 | 1 → 1 |

Aucun changement de l’existence de sortie aux grains testés, aucun premier paquet variable à 60 s ; toutes ces absences sont **sur cette seule journée**, non théoriques. À 1 pb, « aucune ambiguïté au tick » devient incorrect si le dernier prix lui-même est incertain. L'effet observé est néanmoins beaucoup plus faible que l'effacement de l'ordre par les bougies minute. Lorsque la clôture officielle est qualifiée et effectivement disponible, ce test n’impose pas de l’abandonner ; en présence seulement d'un paquet non ordonné, enregistrer séparément l'incertitude de l'ancre et celle de la cause. Relire le résultat en réplication sans déplacer le seuil avant un éventuel essai prédictif.

[Protocole](./PROTOCOL.md), [script](./check.py), [résultats agrégés et empreinte](./metrics.json). `python check.py BTCUSDT-trades-2021-11-15.zip` vérifie SHA-256, continuité des identifiants, trois assertions synthétiques et inclusion de chaque témoin dans l'ensemble joint. Pas d'utilisation ni d'accès aux réserves, pas de test de direction.
