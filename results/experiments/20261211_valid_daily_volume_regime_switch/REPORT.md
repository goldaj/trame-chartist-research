# VALID · À J+1, sélectionner la grammaire par anomalie de volume

La règle bascule vers les bras construits sur le volume lorsque le changement absolu du volume dépasse sa médiane précédente, vers les bras prix sinon. Au moins deux familles figées doivent s’opposer à TWIN pour changer la direction. Les neuf familles de départ sont identiques au diagnostic de plafond. Aucun paramètre ajusté, aucun modèle entraîné.

| Règle | Précision équilibrée | Décisions changées |
|---|---:|---:|
| TWIN | 54,521 % | 0 |
| Volume actuel choisissant la famille | **54,139 %** | 174 |
| Même volume retardé de 7 jours | 54,368 % | 172 |
| Choix inversé | 54,394 % | 185 |
| Prix seul | 53,978 % | 190 |
| Volume seul | 54,555 % | 169 |

Le sélecteur causal corrige 84 décisions et en dégrade 90. L’écart à TWIN est de −0,381 point avec IC apparié [−1,785 ; +1,015] points ; il reste négatif à chacun des cinq retraits d’année. Le volume au bon moment ne surpasse pas le témoin décalé à couverture proche. Son poids de changements est de 9,585 %, dont seulement 48,01 % de réparations. Pour atteindre 60 % à cette couverture, il en faudrait environ 78,6 %. La marge de l’oracle reste une question de sélection, pas un score acquis. Pas de retouche de cette règle sur le lot.

Les cinq bras partagent les mêmes 1 826 dates et la disponibilité ; deux exécutions identiques, bootstrap par mois et réserve fermée. Commande `python research/trame_parallel/valid_daily_volume_regime_switch.py`.
