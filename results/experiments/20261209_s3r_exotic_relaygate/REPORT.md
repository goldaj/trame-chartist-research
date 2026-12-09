# H1-765 · RELAYGATE — aucune situation n'autorise le relais

Sur les 19 752 désaccords d'apprentissage hors pli pré-2017, les huit cases ont toutes un support suffisant (1 940 à 3 045 cas). Mais la meilleure case ne donne que **53,67 %** de victoires lissées à l'innovation, sous les **54 %** fixés avant le test. Résultat : **aucune case active**. La règle gelée et son témoin haché ne quittent jamais les rangs, y compris sur les 19 424 désaccords des 43 800 origines exploratoires.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| CUT (repère externe) | 55,714 % | 0,245642 |
| Relais / rangs / hachage à fréquence nulle | 52,322 % | 0,249067 |
| Moyenne des deux | 51,790 % | 0,249508 |
| Innovation seule | 50,674 % | 0,251321 |

Baisse du relais versus CUT : **−3,392 points**, IC apparié mensuel 95 % **[−4,264 ; −2,475]**. Le résultat ne discrimine **pas** un relais actif d'une règle aléatoire : les deux font zéro changement. Ne pas diminuer le seuil parce que la meilleure case tombe juste en dessous. Les deux décodeurs sont autonomes, ne voient pas l'heure t−1 du jeu cible, ne sont pas eux-mêmes CUT ; seul le sélecteur est intégralement gelé avant 2017, tandis que leurs paramètres ordinaires sont recalés avant chaque mois avec embargo.

Le premier essai s'est arrêté sur une différence de cohorte ; l'alignement final se fait sur les horodatages exacts officiels, avec contrôle d'égalité des labels sur le support commun, aucun changement des règles ni retrait d'origine officielle. Fixture et deux replays privés/agrégés identiques, choix gelé et sources épinglés par empreinte. Aucun poids ni détail par cas publié. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.relaygate_h1_765 exotic765/a
python -m research.token_grammar.relaygate_h1_765 exotic765/b
cmp exotic765/{a,b}/metrics.json
cmp exotic765/{a,b}/private_predictions.npz
cmp exotic765/{a,b}/selection.json
```
