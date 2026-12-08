# D1-414 ROTATIONCROWD — le produit ETH/BTC × positionnement n’ajoute pas de décision

Sur 1 826 jours Bitstamp, l'archive horaire ETH/BTC couvre 697 origines, dont 635 respectent aussi la porte CFTC. Après minimum d'entraînement et embargo, **500 jours** associés à **76 rapports** sont ajustables. Dans l'entraînement, chaque rapport contribue le même poids au total. Le signe moyen des 24 heures varie en moyenne de 0,226 en valeur absolue quand on avance d'une journée.

| Variante | Exactitude équilibrée | Brier | Changements vs TWIN |
|---|---:|---:|---:|
| TWIN | 54,521 % | 0,247736 | 0 |
| Interaction ETH/BTC × positionnement | 54,114 % | 0,247551 | 39 |
| Fusion additive | 54,114 % | 0,247550 | 39 |
| ETH/BTC (+ âges) | 54,114 % | 0,247549 | 39 |
| Positionnement (+ âges) | 54,580 % | 0,247730 | 9 |
| ETH/BTC décalé de 24 h (+ CFTC et interaction) | 54,351 % | 0,247752 | 17 |
| Âges seuls | 54,580 % | 0,247729 | 9 |

**Aucune décision** distinguant la fusion avec produit de la fusion additive. Écart face à TWIN −0,407 point, IC mensuel à 95 % [−1,149 ; +0,271]. Le meilleur Brier descriptif ne correspond pas à une meilleure direction ; aucun gain établi et aucune causalité attribuée à un marché.

[Protocole](PROTOCOL.md), [statistiques et empreintes des archives](metrics.json), [code](../../../research/token_grammar/rotationcrowd_d1.py). Tests : les bougies ETH indisponibles n’affectent pas le calcul, les rapports tardifs et trous restent exclus, les étiquettes futures n'affectent pas l'entraînement. Deux exécutions identiques à l'octet pour agrégats et vecteurs locaux. Réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/rotationcrowd_d1.py daily414/a
```
