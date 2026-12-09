# H1-902 · WICKSTITCH

Deux corps anciens qui se touchent occupent la même région de prix. Le token ferme quand la mèche d’une bougie reconnecte au moins deux régions auparavant disjointes, alors que son corps ne rejoint pas plus d’une région. Ainsi, toucher deux anciennes bougies en zone déjà continue n’est pas une couture. Le test vérifie les régions contre une reconstruction scalaire sur 100 fenêtres synthétiques et l’invariance à l’ajout d’une bougie après fermeture.

| Découpage | Fermetures 2017–21 | TRAIN 2015–16 | TRAIN 2013–16 |
|---|---:|---:|---:|
| M1, couture de régions par la mèche | 23 222 (53,02 %) | 55,698 % | 55,699 % |
| M5, même règle | 7 151 (16,33 %) | 55,729 % | 55,729 % |
| M1, chevauchements individuels sans régions | 34 824 (79,51 %) | 55,620 % | 55,740 % |
| M1, raccord de régions avec le corps seul | 35 348 (80,70 %) | 55,604 % | 55,662 % |
| CUT, référence gelée | — | 55,714 % | 55,714 % |

À la minute, le TRAIN long passe de 4 244 à 8 184 fermetures, mais la prédiction ne s’améliore que de 0,001 point par rapport à TRAIN court. Sur 43 800 origines, le candidat principal est à **−0,015 point contre CUT** (IC95 % par mois **[−0,082 ; +0,054]**), 199 décisions changent et le Brier demeure proche (0,245639 contre 0,245642). L’avance nominale de M5 ou du témoin sans régions ne valide pas la nouvelle règle. Le comptage topologique ferme plus tard (médiane M1 11 min contre 8 pour les chevauchements directs), mais n’établit aucun gain de direction.

[Protocole préalable](PROTOCOL.md) · [Code](../../../research/token_grammar/wickstitch_h1_902.py) · [Métriques et empreintes](metrics.json). Avant lecture des données, correction de la fixture : le corps du témoin touchait initialement les deux intervalles, contrairement au protocole ; l’exemple a été corrigé sans modifier la règle. Deux relectures concordantes. Réserve 2022–26 fermée. Rejouer depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/wickstitch_h1_902.py /tmp/trame-wickstitch
```
