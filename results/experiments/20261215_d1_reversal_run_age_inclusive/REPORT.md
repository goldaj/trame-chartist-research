# J+1 : inclure le pivot stabilise la masse, pas le score

La fixture de subdivision monotone conserve l’âge en masse inclusive. Le test prédit néanmoins bien une autre journée, sur les mêmes 1 826 origines. TWIN et le modèle excluant le pivot sont reproduits.

| Bras | BA |
|---|---:|
| TWIN | 54,521 % |
| OHLC | 54,410 % |
| Âge en masse excluant le pivot | 53,444 % |
| Âge en masse incluant le pivot | 53,394 % |
| Témoin inversé selon le même calcul | 53,444 % |

Le modèle inclusif fait 98 corrections et 117 dégâts ; IC95 mensuel face à TWIN [−2,691 ; +0,323] point. Cette correction de représentation n’augmente pas la prévision. Réserve fermée ; pas de promotion.
