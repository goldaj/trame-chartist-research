# H1 · Sélectionner la minute d’un rebond ne fait pas mieux que CUT

Sur les **8 760 mêmes heures** de 2021, l’ancre mobile émet 4 939 fois, dont 1 300 sans émission de l’ancre figée. Pour 907 autres fenêtres, les deux dates diffèrent. Malgré ces vraies différences de découpage, le coefficient appris en 2020 est nul : **53,807 %**, exactement CUT. L’ancre figée fait **53,728 %** (89 réparations, 96 erreurs ajoutées), et le dernier pas aux mêmes activations **53,357 %** (217/256). Son intervalle [−0,844 ; −0,062] point est exploratoire. Les deux heures avec minute indisponible sont en TRAIN ; elles conservent le repère.

Le signe de l’émission est toujours celui du pas qu’elle sélectionne. On a donc testé une autre **sélection de minute**, pas une nouvelle mesure du sens à cette minute. Pas de preuve de latence de réception, ni de réserve ouverte. `OPENBLAS_NUM_THREADS=1 python run.py CUT.npz MINUTE2020.csv.gz MINUTE2021.csv.gz`.

[Protocole](PROTOCOL.md) · [Métriques](metrics.json).
