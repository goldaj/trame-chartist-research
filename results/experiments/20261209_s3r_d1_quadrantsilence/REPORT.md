# D1-678 · QUADRANTSILENCE

Le classement corps×activité donne un âge conjoint différent du témoin factorisé sur **100 %** des fenêtres ajustées, mais la dernière classe n'est réellement absente des quinze heures précédentes que dans **0,82 %** des cas. Le candidat encode donc surtout l'attente depuis une occurrence récente, rarement une nouveauté totale.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| TWIN | 54,521 % | 0,247736 |
| Âge conjoint | 53,512 % | 0,248045 |
| Âge factorisé | 53,741 % | 0,247940 |
| Ordre retourné | 53,072 % | 0,248109 |
| Sans âge | 53,894 % | 0,247928 |

71 corrections, 88 dégradations ; −1,008 point sur le repère (IC 95 % par mois [−2,323 ; +0,416]). L'âge conjoint ne dépasse ni la lecture factorisée ni le socle dépouillé. L'alphabet binaire classe les corps nuls avec les négatifs, comme prévu ; ne pas lire l'absence de classe comme un déplacement de prix.

1 826 origines, dont 1 706 ajustées, repli TWIN ailleurs. Générateur causal, corpus épinglé, fixtures et deux replays identiques octet pour octet. Premier calcul 0,687 s. Pas de réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.quadrantsilence_d1_678 daily678/a
python -m research.token_grammar.quadrantsilence_d1_678 daily678/b
cmp daily678/{a,b}/metrics.json
cmp daily678/{a,b}/private_predictions.npz
```
