# H1-903 · INVERSEBREAK

Les signes du corps et des mèches se traduisent l’un dans l’autre jusqu’à ce qu’une même lettre puisse avoir deux traductions. Le token ferme quand les deux sens de traduction sont réfutés **à des instants distincts**. Deux mots de mêmes lettres ont des coupures différentes : (+,+),(+,−),(−,−) ferme ; (+,+),(−,−),(+,−) ne ferme pas, parce que les deux réfutations arrivent en même temps. Le test scalaire sur 100 mots synthétiques et l’extension du préfixe donnent les mêmes premières coupures.

| Découpage | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, les deux à des instants distincts | 34 066 (77,78 %) | 55,691 % | 55,626 % |
| M5, même règle | 27 427 (62,62 %) | 55,710 % | 55,711 % |
| M1, simultanéité admise | 43 487 (99,29 %) | 55,717 % | 55,599 % |
| M1, dès la première réfutation | 43 726 (99,83 %) | 55,672 % | 55,717 % |
| CUT, référence gelée | — | 55,714 % | 55,714 % |

La simultanéité bloque 9 421 fenêtres M1 qui émettraient avec la règle large. Parmi les 34 066 fermetures M1, la deuxième réfutation arrive 2 minutes après la première en médiane ; 21 367 fenêtres ferment aussi en M5. Le candidat principal change 508 décisions et fait **−0,088 point contre CUT** (IC95 % par mois **[−0,193 ; +0,022]**). Brier 0,245637 contre 0,245642 ; ces variations n’établissent aucun gain. Le TRAIN long ajoute 9 974 fenêtres M1 fermées mais n’aide pas la direction dans cet essai.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/inversebreak_h1_903.py) · [Métriques et empreintes](metrics.json). La correction de l’unité de l’écart d’âge dans les métriques et de la convention de signe du témoin à réfutation unique conserve exactement toutes les probabilités ; deux relectures concordantes du code publié. Données individuelles privées, réserve 2022–26 fermée. Rejouer depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/inversebreak_h1_903.py /tmp/trame-inversebreak
```
