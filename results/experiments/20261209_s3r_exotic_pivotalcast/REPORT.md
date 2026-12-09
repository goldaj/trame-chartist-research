# H1-868 · PIVOTALCAST

Vote des bougies : si la majorité au nombre et la majorité pondérée par volume sont opposées, une **seule barre** peut-elle faire basculer le verdict pondéré lorsqu'on la retire ? Le premier préfixe avec cette propriété ferme le token dans **20 585 heures sur 43 800 (47,0 %)**. La direction atteint **55,733 %**, contre **CUT 55,714 %** : +0,019 point (IC 95 % par blocs mois [−0,034 ; +0,069], 134 choix modifiés). Aucun gain établi.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Un seul pivot, M1 | 20 585 | 55,733 % |
| Au moins deux pivots, M1 | 18 884 | 55,694 % |
| Désaccord seul, M1 | 30 333 | 55,716 % |
| Un seul pivot, M5 | 4 898 | 55,692 % |
| CUT | — | 55,714 % |

Les variantes peuvent émettre dans des fenêtres communes, mais à des moments différents. La première fermeture par pivot unique arrive typiquement à 10 minutes contre 25 min à M5. Le TRAIN long ajoute 4 943 fermetures à celles du TRAIN court (5 319) sans hausse, 55,738 % à 55,733 %, valeurs nominales. Un pivot est une barre agrégée, pas nécessairement un acteur ni une transaction. Ne pas traiter une preuve interne du changement de majorité comme une prédiction démontrée du BTC.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/pivotalcast_h1_868.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/pivotalcast_h1_868.py local_pivotalcast
```
