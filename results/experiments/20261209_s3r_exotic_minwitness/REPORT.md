# H1-753 · MINWITNESS — le suffixe stable ne prédit pas mieux

Le plus court suffixe stable mesure **12 h** en médiane et diffère de 8 h sur **90,90 %** des origines ajustables. Dans **73,08 %** des cas, une preuve seulement ponctuelle serait plus courte. Le découpage est donc réellement différent d'un suffixe fixe et de la première coïncidence.

| Bras | Exactitude équilibrée | Brier |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Suffixe certifié, longueur et composition | 55,722 % | 0,245641 |
| Longueur seule | 55,759 % | 0,245631 |
| Champs de la fenêtre complète seuls | 55,732 % | 0,245646 |
| Suffixe fixe 8 h | 55,688 % | 0,245654 |
| Témoin avec ordre tourné | 55,720 % | 0,245660 |

Le candidat change 1 347 décisions : 675 corrections, 672 dégradations ; écart +0,0077 point, IC 95 % par mois [−0,183 ; +0,181] point, borne inférieure corrigée −0,204. Ni le léger avantage numérique de la longueur seule (bras de contrôle non validé), ni la longueur médiane ne justifient un nouveau repère. La rotation préserve la phrase et l'histogramme, mais pas les voisinages aux deux jonctions ; elle reproduit presque le score candidat.

Exploration 2017–21 : 43 800 origines, couverture complète, 43 056 ajustées ; repli CUT ailleurs. Pas de nouvelle comparaison G1/G2/CX96 sur support identique. Empreintes du code, protocole gelé et sources dans `metrics.json`. Fixture histogrammes constants et résistance à une modification future vérifiées. Deux rejouements, sorties agrégées et privées identiques octet pour octet ; premier calcul mural 1,392 s. Aucun accès à la réserve 2022–26.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.minwitness_h1_753 exotic753/a
python -m research.token_grammar.minwitness_h1_753 exotic753/b
cmp exotic753/{a,b}/metrics.json
cmp exotic753/{a,b}/private_predictions.npz
```
