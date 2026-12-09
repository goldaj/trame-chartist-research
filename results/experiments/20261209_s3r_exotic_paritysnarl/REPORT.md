# H1-907 · PARITYSNARL

Une bougie relie son type de corps à son type de mèche ; le sens de variation du volume impose aux deux rôles des signes latents égaux ou opposés. On ne ferme que quand une **nouvelle paire** rend impossible tout choix cohérent sur l’ensemble des relations. Une paire déjà vue qui se contredit ne peut pas produire ce token. Sur le carré synthétique, trois égalités et une inégalité rendent l’ensemble impossible, mais quatre égalités ne donnent qu’un cycle compatible. Les lectures passées restent inchangées à l’extension du mot.

| Règle | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, contradiction par nouvelle arête | 4 086 (9,33 %) | 55,671 % | 55,686 % |
| M5, même règle | 1 896 (4,33 %) | 55,770 % | 55,770 % |
| M1, toute contradiction, y compris paire répétée | 43 369 | 55,653 % | 55,690 % |
| M1, cycle sans parité | 38 349 | 55,709 % | 55,729 % |
| CUT gelé | — | 55,714 % | 55,714 % |

À la minute, l’écart principal sur 43 800 origines vaut **−0,028 point** (IC95 % par mois **[−0,094 ; +0,036]**). 4 086 fermetures contre 43 369 si on accepte les contradictions directes : la plupart des contradictions ne sont pas un cycle neuf. Le meilleur chiffre ponctuel M5 n’est pas le contraste principal préspécifié et ne suffit pas à changer la référence. Les fermetures M1 passent de 249 en TRAIN court à 487 en TRAIN long.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/paritysnarl_h1_907.py) · [Métriques et empreintes](metrics.json). Deux répliques cohérentes. Données individuelles privées, réserve 2022–26 fermée.
```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/paritysnarl_h1_907.py /tmp/trame-paritysnarl
```
