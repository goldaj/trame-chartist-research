# BTC H+1 : âge en activité du run avec ou sans le premier mouvement

L'âge inclusif produit le même ratio de masse dans la fixture où le mouvement de renversement est subdivisé. Le test prédictif emploie les mêmes origines 2020/21 (8 760 puis 8 759), mêmes heures closes et même moteur 2019. OHLC et CUT reproduits.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| Âge excluant le pivot | 56,641 % | 53,211 % |
| Âge incluant le pivot | 56,711 % | 53,040 % |
| Âge après inversion | 56,528 % | 53,097 % |

Le vrai découpage inclusif fait 97 corrections pour 108 dégâts puis 98 pour 166, et devient moins bon que son témoin en 2021. IC95 mensuel vs CUT [−0,414 ; +0,225] puis [−1,317 ; −0,307] point. On gagne une propriété de représentation, pas un signal. Réserve fermée.
