# D1-687 · LEVELSEAM — mieux couper le graphe ne prédit pas mieux

La coupure adaptative n'est pas au milieu dans **90,04 %** des fenêtres. La densité moyenne de liens entre les deux phrases est **19,63 %**, contre **33,30 %** au milieu et **32,45 %** pour l'ordre perturbé. Le mécanisme trouve donc réellement des niveaux qui se séparent dans le temps. La coupure est choisie dans une fenêtre déjà complète à l'origine, sans redécoupage d'un token émis auparavant.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Frontière de densité minimale | 53,004 % | 0,247907 |
| Frontière fixe | 53,300 % | 0,247846 |
| Chronologie perturbée | 53,690 % | 0,247820 |
| Sans frontière | 54,106 % | 0,247706 |

72 corrections et 98 dégradations ; **−1,517 point**, IC 95 % par mois **[−2,966 ; −0,104]**, contre TWIN. La séparation du graphe est utile pour décrire la forme observée mais ne fournit pas ici un meilleur signal directionnel. Les trois champs de frontière ne justifient pas de complexifier ce socle.

1 826 origines, 1 706 ajustées ; cibles et actualisation mensuelle inchangées. Prix constants, changement de futur, permutations et double replay exact vérifiés ; 0,737 s mural CPU au premier calcul. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.levelseam_d1_687 daily687/a
python -m research.token_grammar.levelseam_d1_687 daily687/b
cmp daily687/{a,b}/metrics.json
cmp daily687/{a,b}/private_predictions.npz
```
