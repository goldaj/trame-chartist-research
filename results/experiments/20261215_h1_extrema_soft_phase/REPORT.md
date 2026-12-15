# BTC H+1 : moyenner les dates de quasi-extrême

Mêmes origines (8 760 puis 8 759), mêmes heures fraîches et mêmes modèles de référence. Fixture : un léger écart fait basculer le maximum dur d'une position à une autre, mais ne change pas la moyenne de phase des quasi-maxima. Prédictions et métriques des bras CUT, OHLC et dates dures reproduites à l'identique.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Dates dures | 56,612 % | 53,381 % |
| Phase moyenne ±5 pb | 56,737 % | 53,140 % |
| Phase moyenne tournée | 56,515 % | 53,245 % |

Le lissage augmente la stabilité du descripteur, pas celle de la prévision : IC95 de l'écart vs CUT [−0,645 ; +0,454] puis [−1,081 ; −0,214] point, 245 réparations / 253 dégâts puis 195 / 254. La rotation est même meilleure en 2021. Pas de promotion ; réserve intacte.
