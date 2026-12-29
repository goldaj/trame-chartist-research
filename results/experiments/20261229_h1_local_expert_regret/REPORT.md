# H+1 : le regret local des experts ne sélectionne aucun routeur en calibration

[Protocole avant score](PROTOCOL.md) · [Code](run.py) · [Agrégats](METRICS.json). Deux replays identiques octet pour octet, 16 SHA, 95 fixtures/contrôles et 364 préfixes. TRAIN 4215 origines ; CAL 4416, puis deux fenêtres TEST distinctes. 18 scores, aucun accès à la réserve.

| Bras | Août–sept. 2019 BA | Novembre–déc. 2019 BA | Borne basse vs LAST (pp) |
|---|---:|---:|---|
| LAST | 54,954 | 57,019 | 0,000 / 0,000 |
| COUNT | 55,268 | 57,022 | 0,078 / -0,149 |
| VOTE | 53,344 | 51,726 | -4,488 / -7,605 |
| FIXED | 54,954 | 57,019 | 0,000 / 0,000 |
| REGRET24 | 52,705 | 53,619 | -4,780 / -5,453 |
| REGRET168 | 54,479 | 56,961 | -2,647 / -1,483 |
| REGRET-CAL | 54,954 | 57,019 | 0,000 / 0,000 |
| REGRET-RETARD | 54,954 | 57,019 | 0,000 / 0,000 |
| REGRET-UNWEIGHTED | 54,954 | 57,019 | 0,000 / 0,000 |

La fenêtre 24h fait 187 réparations/223 dégâts et 141/189. La fenêtre 168h est moins mauvaise : 113/124 et 90/93, mais ne bat pas LAST, même dans la deuxième fenêtre où l'écart est faible. FIXED sélectionne LAST ; CAL ne qualifie ni 24 ni 168h. REGRET-CAL, retard et version non pondérée du routeur sélectionné sont donc exactement LAST, zéro changement, et ne constituent pas trois preuves indépendantes. Les bras 24/168 sont témoins testés, pas candidats promus. COUNT gagne quatre décisions sans dégât dans la première fenêtre, mais une réparation/un dégât ensuite ; pas de transfert. La connaissance des réponses passées ne suffit pas lorsqu'on sélectionne sur la perte des dernières heures. Tester ensuite la stabilité de l'erreur conditionnelle *dans un même état*, en CAL, plutôt qu'un gagnant global sur fenêtre glissante. Aucun score 60 % confirmé.
