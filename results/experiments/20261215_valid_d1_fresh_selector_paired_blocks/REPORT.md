# VALID — Apprendre vite bat le retard dans un lot, pas le repère
Le même routeur J+1 est rejoué sans ajustement. Les intervalles ci-dessous proviennent de 8 192 tirages par mois UTC. Il s’agit d’un diagnostic exploratoire, pas d’une confirmation sur données indépendantes.

| Contraste de précision équilibrée | 2020, points | 2021, points |
|---|---:|---:|
| Quotidien frais moins TWIN | +1,481 [−3,044 ; +7,667] | −0,081 [−1,875 ; +1,883] |
| Quotidien frais moins retard de 7 jours | +0,020 [−2,989 ; +2,774] | **+2,460 [+0,811 ; +4,171]** |

En 2021, supprimer n’importe quel mois laisse **+2,08 à +2,99 points** contre le retard. Sept mois ont un solde net de directions positives, quatre sont à égalité et un est négatif (+9 directions au total) : ce n’est pas un seul mois chanceux. En revanche, en 2020, le gain contre TWIN repose fortement sur août (+2,56 points de contribution pour +1,48 annuel). Le retrait du mois le plus favorable peut rendre le gain négatif. Aucun des intervalles Brier face à TWIN ou au retard n’exclut zéro.

**Conclusion** : il y a un coût observable au fait de priver ce routeur des sept dernières réponses en 2021 ; la version sans délai n’offre toujours pas d’avantage robuste face à TWIN. Cela motive de conserver le retour rapide comme protocole, pas de promouvoir ce routeur.

Rejeu un fil sous verrou VALID : `PYTHONPATH=. python check.py selector.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Routeur](../20261215_d1_prequential_three_expert_loss_switch/REPORT.md). Réserve fermée.
