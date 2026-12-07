# H1-278 — RIVET : gain brut de 0,030 point, non confirmé

RIVET qualifie la position de la huitième clôture par rapport à une ancre de sept clôtures pondérées par leurs volumes. Il s'agit d'une moyenne de clôtures, pas d'un VWAP de transactions.

| Variante | Exactitude équilibrée | Brier | Changements vs CUT |
|---|---:|---:|---:|
| CUT gelé | 55,7143 % | 0,245642 | 0 |
| RIVET | 55,7439 % | 0,245568 | 1 249 |
| Ancre uniforme | 55,6909 % | 0,245572 | 1 284 |
| Volumes déplacés | 55,7180 % | 0,245576 | 1 255 |

Écart RIVET−CUT +0,030 point, IC95 % apparié [−0,143 ; +0,212], 31 mois sur 59 au-dessus de CUT. Les intervalles appariés recouvrent aussi zéro contre les deux autres témoins. Le léger mieux du Brier est partagé par les témoins. Masse équilibrée modifiée 2,852 % ; même une correction parfaite sur ces seules décisions ne suffirait pas au seuil 60 %. Ne pas changer CUT.

Tests sur pondération, échelle, trou, futur, labels ; le tampon de division a été mis en flottant pour la fixture entière avant lecture BTC. Deux calculs identiques sur 43 800 origines 2017–21 ; aucune réserve ni ordre. Protocole `abdc133831bf394967d8469d63a9d79133a64eaa`. Code `research/s3r_exotic/rivet_h1_278.py` ; `python -m research.s3r_exotic.rivet_h1_278 --out exotic278`. [Métriques](metrics.json).
