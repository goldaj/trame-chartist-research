# Les quantiles repo ne battent pas le témoin horaire

[Protocole](PROTOCOL.md) · [Code](check.py). `PYTHONPATH=. OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python check.py <cache de l'audit VALID>`. Archives et cohortes officielles épinglées ; Python/NumPy/SciPy CPU, sans aléa. Garde primaire 15 h ET par reconstruction du calendrier à partir des journées de transaction communes, et sélection appariée de 16 h à 23 h ET pour laisser une heure de marge. Ce calendrier reste une approximation historique de réception ; les deux observations de contingence et les paires qui les emploient au retard sont exclues.

TRAIN : **3 467 heures**, 434 publications. MONITOR : **3 989 heures**, 499 publications distinctes (une fenêtre chevauche la frontière annuelle). Références sur les mêmes origines et même seuil par cas.

| Bras | Total MONITOR | 2020 | 2021 | Brier MONITOR | Corrections / nouvelles erreurs vs CUT |
|---|---:|---:|---:|---:|---:|
| CUT | 54,664 % | 56,295 % | 53,011 % | 0,24597 | 0 / 0 |
| Horloge seule | 55,307 % | 56,815 % | 53,780 % | 0,24528 | 145 / 120 |
| Niveau et écart médians | 54,086 % | 54,914 % | 53,237 % | 0,25013 | 609 / 638 |
| Médianes + dispersions | 51,874 % | 52,929 % | 50,797 % | 0,25605 | 752 / 871 |
| Même contenu retardé | 50,885 % | 51,802 % | 49,948 % | 0,26061 | 790 / 949 |

Le contenu courant bat le témoin retardé, mais perd face à l'horloge seule, à CUT et aux médianes seules sur les deux années. L'horloge seule est un résultat exploratoire de **+0,643 point** sur cette tranche, pas la preuve d'un effet du repo, d'une amélioration sur toutes les heures BTC, ni d'un intervalle positif. Préférer un audit par blocs et un témoin horaire apparié hors annonces si réexamen. Aucun bras repo promu, aucun accès 2022–26.
