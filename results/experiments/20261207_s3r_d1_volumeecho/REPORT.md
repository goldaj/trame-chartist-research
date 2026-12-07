# D1-358 · VOLUMEECHO : ne pas confondre ordre et information nouvelle

La grammaire sépare volume avant réponse de prix et volume observé pendant la réponse. Elle rencontre 8 738 et 8 868 paires respectivement sur les 1 706 jours ajustés ; 431 fragments finissent par un pic de volume encore sans réponse. Pas de clôture fictive. Les deux décodeurs font nominalement mieux avec l’ordre réel qu’avec les volumes permutés, mais moins bien que TWIN.

| Bras | Direction J+1 équilibrée | Brier ↓ |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Linéaire, réel | 53,301 % | 0,248436 |
| Linéaire, permuté | 51,571 % | 0,248442 |
| Couche tanh, réel | 52,877 % | 0,248355 |
| Couche tanh, permuté | 51,394 % | 0,248200 |
| Marges seules, linéaire / tanh | 52,393 % / 52,097 % | 0,247860 / 0,247974 |

Sur 1 826 décisions, l’écart tanh réel–permuté est de +1,483 point (IC apparié par mois [−0,227 ; +3,166]) et l’écart à TWIN de −1,644 (IC [−3,453 ; +0,125]). La couche cachée ne donne pas une meilleure direction que le correctif linéaire et ce résultat ne justifie pas d’en augmenter la taille sur ce lot.

[Protocole](PROTOCOL.md), [code](../../../research/token_grammar/volumeecho_d1.py), [agrégats](metrics.json). Deux répliques identiques ; garde temporelle, collision et fragment ouvert testés. `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/volumeecho_d1.py daily358/a`. Entrées épinglées ; aucune sortie individuelle publiée, réserve fermée.
