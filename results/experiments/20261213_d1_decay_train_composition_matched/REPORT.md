# J+1 · À nombre de jours égal, l’époque d’entraînement change fortement le résultat

Sur **les mêmes 365 jours de 2021**, TWIN fait **55,698 %**. À **360 jours TRAIN**, le correcteur à intervalles réels passe de **45,521 %** (TRAIN 2017) à **54,479 %** (TRAIN 2020), soit **8,959 points** d'écart. À parts égales par année, quadrupler le mélange de **360 à 1 440 jours** ne remonte le score que de **50,374 % à 51,338 %** (+0,964 point). À 1 440 jours, le correcteur répare 18 erreurs de TWIN et en ajoute 34 ; le témoin sans intervalles fait 51,592 %. 

| TRAIN | Comptes seuls | Intervalles réels | Intervalles fixes |
|---|---:|---:|---:|
| 2017, 360 j | 44,103 % | 45,521 % | 44,959 % |
| 2018, 360 j | 50,147 % | 49,345 % | 54,026 % |
| 2019, 360 j | 50,560 % | 51,095 % | 50,801 % |
| 2020, 360 j | 53,075 % | 54,479 % | 52,594 % |
| Mélange 2017–20, 360 j | 52,835 % | 50,374 % | 50,161 % |
| Mélange 2017–20, 1 440 j | 51,592 % | 51,338 % | 51,592 % |

Le nombre d’exemples n’explique donc pas à lui seul les écarts de l’essai précédent. Le régime, la distribution des entrées et les coefficients changent ensemble avec l’année ; ne pas sélectionner 2020 rétroactivement pour faire mieux sur 2021. Le petit mélange est réellement imbriqué dans le grand, mais le contraste tient aussi à l'espacement des observations. Comparaison descriptive, aucun gain sur TWIN (IC mensuel du grand mélange −8,536 à +0,033 points) et pas de confirmation indépendante.

Le pilote 2020 initial (364 jours, **55,309 %**) est reproduit avant contrôle. Empreintes, deux fixtures de grammaire et trois de clôture UTC passées. Aucun accès à la réserve. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python replay.py input daily39/private_predictions.npz`. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
