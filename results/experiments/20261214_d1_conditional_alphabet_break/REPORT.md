# À J+1, fermer sur une transition inconnue dégrade TWIN

| Bras | TRAIN long → 2020 | TRAIN long → 2021 | TRAIN 2020 → 2021 |
|---|---:|---:|---:|
| TWIN | 56,696 % | 55,838 % | 55,838 % |
| Innovation conditionnelle | 56,487 % | 53,042 % | 53,824 % |
| Innovation marginale, mêmes fronts | 56,487 % | 53,042 % | 53,824 % |
| Lettre brute, mêmes fronts | 56,487 % | 53,042 % | 53,824 % |
| Apprentissage des transitions inversées | 56,607 % | 55,289 % | 54,189 % |
| Nouveauté marginale sans condition | 55,752 % | 55,008 % | 56,095 % |

366 puis 364 origines communes, dont 365 et 362 avec fenêtres spot complètes. En 2021, l’alphabet conditionnel donne **191 fermetures**, contre **14** pour le marginal ; pourtant les trois lettres comparées aux mêmes fronts ont les mêmes scores au millième de point. Le conditionnel corrige 16 erreurs et en crée 26 au pli long, borne du delta **−5,232 points**. Le petit avantage du témoin marginal sur le pli récent ne se retrouve pas au pli long et ne valide pas cette famille. Aucun gain stable, aucune promotion.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](metrics.json). `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 timeout 60s python check.py KRAKEN_BTC_60 TWIN_NPZ`. Inputs vérifiés et antérieurs à 2022 ; aucune sortie par date, pas de réserve.