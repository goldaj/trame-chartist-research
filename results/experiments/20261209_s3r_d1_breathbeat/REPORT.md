# D1-673 · BREATHBEAT — le rythme s'aligne, la direction ne suit pas

Après retrait d'un pas dans chaque phrase, le taux de substitutions tombe de **42,76 %** (même position de retrait) à **22,06 %**. Sur 77,61 % des fenêtres, l'alignement mobile améliore le témoin fixe. Mais renverser la seconde phrase avec le même nombre de choix donne **22,81 %** : une grande partie du gain est donc compatible avec la souplesse de l'alignement, pas une répétition chronologique.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Alignement souple | 52,859 % | 0,248036 |
| Phrase renversée | 54,122 % | 0,247591 |
| Retrait au même index | 53,614 % | 0,247968 |
| Marges seules | 53,631 % | 0,247790 |

L'alignement souple corrige 59 décisions, en dégrade 90 (149 modifiées). Écart à TWIN −1,661 point, IC à 95 % par mois [−3,059 ; −0,271] point. Ni une faible distance de réécriture ni une suite musicalement ressemblante n'établit un signal. Le témoin à index commun a huit possibilités contre 64 ; l'ordre retourné garde 64 possibilités et constitue le meilleur contrôle du budget de recherche.

1 826 origines, 1 706 ajustées, repli TWIN ailleurs. L'édition ne change ni l'heure d'origine ni les labels ; aucune réserve ouverte. Fixture d'un battement décalé, invariance de prix et à une modification future vérifiées ; deux replays identiques et 0,659 s au premier calcul. Sources, protocole gelé et code épinglés dans les métriques.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.breathbeat_d1_673 daily673/a
python -m research.token_grammar.breathbeat_d1_673 daily673/b
cmp daily673/{a,b}/metrics.json
cmp daily673/{a,b}/private_predictions.npz
```
