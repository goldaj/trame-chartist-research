# H1-149 · TRICOLOUR

**Un vote de trois cotations quotidiennes n’améliore pas la direction H1.** Incorporer USD et EUR sur Bitstamp et USDT sur Binance donne **55,64 % contre 55,71 %** pour CUT (écart −0,078 point ; IC apparié mensuel 95 % [−0,234 ; +0,071]). Sur les 30 550 heures ajustables, 56,09 % contre 56,21 %. Aucun gain face aux deux témoins ; 1 006 décisions modifiées. Le Brier baisse de 0,245642 à 0,245601, sans mesure d’incertitude comparative pour cet écart.

| Variante | Sur les 43 800 origines | Heures ajustables |
|---|---:|---:|
| CUT seul | 55,71 % | 56,21 % |
| Vote à trois cotations | 55,64 % | 56,09 % |
| EUR remplacé par USD de la veille | 55,66 % | 56,12 % |
| Vrai vote décalé d'un jour | 55,64 % | 56,09 % |

Les trois signes natifs de rendement D1 coïncident sur **1 303/1 388 jours (93,88 %)** éligibles, qui alimentent 33 308 origines H1. Le modèle garde CUT là où l'historique exact manque ou quand le pli ne dispose pas encore de 720 résidus antérieurs. On ne joint que des jours dont la clôture est connue au moins une heure avant la prévision. Il s’agit de trois cotations mais de deux bourses ; le changement USD/EUR/USDT ne permet pas une attribution causale de place ou de devise.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_149_TRICOLOUR.md) · [Code](../../../research/s3r_exotic/tricolour.py) · [Métriques et provenance](metrics.json). Tests de date manquante, causalité, échelle et deux exécutions exactes sur caches vérifiés. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.tricolour --private euroview_sources --out exotic149`. Réserves intactes et pas de nouveau téléchargement.
