# D1-804 · PALIPULSE

**Les durées en miroir et les volumes asymétriques ne battent pas TWIN.** Le fragment attend quatre courses directionnelles contiguës, closes, de durées x,y,y,x et x différent de y. Une cinquième course prouve la fin de la précédente. Le signe du contraste de volume moyen des deux courses externes doit s’opposer à celui des deux internes. Les tics neutres cassent le motif ; aucun raccord artificiel. Ni le volume ni l’amplitude de la cinquième course ne sont utilisés.

| Variante | Jours d’émission | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, volumes d’asymétrie opposée | 1 369 | 51,811 % | 53,429 % |
| M5, même règle | 859 | 52,953 % | 53,292 % |
| M1, sans condition de volume | 1 597 | 51,175 % | 53,005 % |
| M1, asymétries de même signe | 1 419 | 51,369 % | 52,241 % |
| TWIN gelé | repli, 1 826 jours | 54,521 % | 54,521 % |

La règle M1 ferme 75,0 % des jours, à 118 min en moyenne ; M5 47,0 %, à 176 min. Sur les **646** jours où les deux ferment, M1 long 54,149 %, M5 long 53,068 %, mais TWIN 56,503 %. Sur l’ensemble, M1 long change 192 décisions et perd 1,092 point face à TWIN (IC 95 % par mois [−2,602 ; +0,353]). Brier 0,248079 vs 0,247736. Le nombre de fermetures TRAIN M1 passe de 86 à 173, avec un score nominal plus élevé, sans supériorité établie. La moyenne de fermeture plus tôt en M1 mélange résolution, nombre de tics et populations de motifs.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/palipulse_d1_804.py) · [Métriques et empreintes](metrics.json). Deux répliques identiques à l’octet ; fixtures de fermeture, de pause, de changement d’échelle du volume et de non-réécriture. La réserve 2022–26 est fermée ; les prédictions restent privées. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/palipulse_d1_804.py /tmp/trame-palipulse
```
