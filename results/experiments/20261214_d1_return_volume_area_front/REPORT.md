# J+1 · L’ordre rendement-volume crée un front, sans gain de direction

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | TWIN | Aire ordonnée | Covariance instantanée | Volume tourné | Direction nette | Borne basse aire − TWIN |
|---|---:|---:|---:|---:|---:|---:|---:|
| long (554 émissions) | 2020 | 56.696 % | 56.460 % | 57.728 % | 53.982 % | 56.135 % | -2.526 pt |
| long (554 émissions) | 2021 | 55.838 % | 55.020 % | 55.570 % | 52.845 % | 55.265 % | -3.044 pt |
| near (206 émissions) | 2021 | 55.838 % | 54.996 % | 55.838 % | 55.289 % | 53.286 % | -3.093 pt |

207 puis 172 fenêtres déclenchent, dont 202 et 167 avant le dernier bloc. À ce même front, l’aire s’oppose 89/62 fois à la covariance sans ordre et 144/119 fois au volume tourné. Son signe précoce est donc distinct de ces témoins. Mais avec TRAIN long, il corrige 14/9 cas et en dégrade 15/12, perdant face à TWIN les deux années. Un Brier légèrement meilleur en 2021 ne démontre pas une meilleure direction. Le témoin sans ordre gagne ponctuellement en 2020 sur six changements, sans réplication.

La fixture inverse la polarité sous renversement du temps, le front ne change pas si l’on coupe le chemin après émission, et les vérifications UTC et BA TWIN de référence passent. Ne pas promouvoir. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES TWIN.npz`. Aucun prix, signal individuel ni réserve.
