# D1-71 · TRANSPORT

Le coût de transport temporel entre hausses et baisses donne **53,33 %**, contre **54,52 %** pour TWIN (−1,20 point, IC apparié mensuel 95 % [−2,50 ; +0,14]) sur les mêmes 1 826 jours. Les témoins atteignent 53,91 % (moments) et 53,87 % (ordre décalé). Aucun gain directionnel ou probabiliste au-dessus de TWIN.

| Version | Précision équilibrée | Brier |
|---|---:|---:|
| TWIN seul | 54,52 % | 0,247736 |
| TWIN + transport | 53,33 % | 0,247781 |
| TWIN + transport sur le passé réordonné | 53,87 % | 0,247767 |
| TWIN + centres et masses | 53,91 % | 0,247791 |

Sur **1 695 jours (92,8 %)**, le coût de transport absolu dépasse strictement la distance entre centres : le token voit davantage qu'un décalage d'heure moyen. Sa composante *signée*, elle, est exactement l'écart de centres normalisé. La première fixture a signalé que cette identité nécessite deux distributions de masse 1 ; restreinte aux cas valides, elle passe sans changer la convention préfixée pour les jours sans un des deux signes. Il n'y en avait aucun dans la cohorte évaluée. La fixture de deux profils à masses et centres identiques mais de dispersion différente reste positive. Pas de promotion : la nouvelle information de description ne s'est pas traduite en prévision.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_71_TRANSPORT.md) · [Code](../../../research/s3r_d1/transport.py) · [Agrégats](metrics.json). TWIN reproduit au bit près ; fixtures d'échelle, inversion et causalité et double exécution passées. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.transport --out daily71`. Réserves intactes.
