# H+1 — La porte stricte ne couvre pas assez d'erreurs

[Protocole avant analyse](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). 14 évaluations de plafonds (7 bras × 2 fenêtres), deux replays identiques, 16 SHA, 125 fixtures de porte, 364 préfixes. 4 215 TRAIN, 4 416 hors fit, 1 335 + 1 335 DEV. 14 candidats avec la référence, 8 signatures distinctes dans chaque fenêtre.

| Fenêtre | LAST | Union LAST | Union COUNT et totale | Oracle porte 3 | Oracle porte 2 | Oracle porte 1 | Réparations porte 3/2/1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | 54,954 % | 54,954 % | 78,743 % | 57,649 % | 62,517 % | 65,262 % | 35 / 98 / 134 |
| 2019NovDec | 57,019 % | 57,019 % | 81,498 % | 58,904 % | 65,450 % | 67,797 % | 25 / 112 / 143 |

**Conclusion.** Contrairement à J+1, les LAST mensuels ne fournissent aucune réparation supplémentaire, la diversité vient des COUNT. Le plafond de la porte 3 n'atteint pas 60 % : 57,649 % et 58,904 %, nécessitant respectivement 187,25 % et 158,14 % du gain disponible. La porte 2 a une couverture suffisante en théorie (62,517 % puis 65,450 %, minimum sans un jour 61,988 % puis 65,047 %). Elle exigerait 66,72 % puis 35,35 % du gain accessible, toutes dégradations évitées ; une vraie sélection n'a pas cette garantie. Les scores du lot parent ne sont pas des plafonds. Le plafond des COUNT libres est de 78,743 % puis 81,498 %. Le problème est donc double : accès aux corrections puis choix causal ; un test plus souple doit être défini avant le prochain DEV, pas sélectionné sur ces fenêtres. Aucun nouveau candidat promu, aucun 60 % prévisionnel validé. Réserve fermée.
