# H1-858 · NUMERARYREPAIR

Une inversion du BTC en dollars devient une répétition du mouvement initial en onces d'or **406 fois sur 3 334 heures communes** (12,2 %). Avec cette frontière, la direction H+1 du BTC/USD est prédite à **55,526 %**, contre **55,799 % pour CUT** sur le même support. Écart −0,273 point, IC 95 % par blocs mois [−0,545 ; +0,001], 33 décisions modifiées. Le score complet avec CUT intact ailleurs est 55,693 % contre 55,714 %. La coupe ne donne aucun gain établi.

| Même support | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Inversion USD, répétition en or | 406 | 55,526 % |
| Inverse : répétition USD, inversion en or | 378 | 55,682 % |
| Même règle, or décalé de 15 minutes | 377 | 55,649 % |
| Inversion BTC seule, champs sans or | 3 050 | 55,888 % |
| CUT | — | 55,799 % |

Le témoin sans or ne mesure pas un gain indépendant sur les données BTC déjà explorées. TRAIN 2013–16 couvre 2 370 heures dont 295 fermetures, contre 1 430 et 245 en 2015–16 (55,524 % nominal du candidat). L'or est [BID au comptant](https://github.com/kevingtlin/Market-Data-Lab/tree/b60bd71d0e34a42cb962daf688ff252e73f409ca/xauusd/bid/m1), pas PAXG, limité à douze mois disjoints et aux heures où les cotations étaient fraîches selon le filtre. La définition du token change bien, la cible reste en USD. L'heure de première réception du flux n'est pas démontrée.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/numeraryrepair_h1_858.py). Deux sorties identiques (agrégats et prédictions privées). Sources d'or épinglées sous exotic830, historique Bitstamp sous input. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/numeraryrepair_h1_858.py local_numeraryrepair
```
