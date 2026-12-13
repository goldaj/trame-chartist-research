# GRAM : un signal conjoint peut être invisible à un décodeur compétent sur les marges

[Protocole](PROTOCOL.md) · [Code](check.py), `OPENBLAS_NUM_THREADS=1 python check.py`, assertions passées. Trois fragments de longueur deux, chacun ascendant ou descendant ; la cible construite est le produit des trois orientations. Les symboles de surface de TEST n’existent pas dans TRAIN, mais l’ordre relatif se conserve. Même taille, même inventaire pour les permutations internes ; aucune lecture après les trois fragments.

| Décodeur ou témoin | Score sur 32 cas synthétiques |
|---|---:|
| Ridge, rangs et produits par paires | 50 % |
| Ridge, un produit d’ordre trois | 100 % |
| Paire triée supprimant son ordre | 50 % |
| Règle gloutonne qui refuse une première coupe d’impureté nulle | 50 % |
| Arbre autorisé à descendre aux trois orientations | 100 % |

Pour n’importe quel bit ou paire de bits, toutes les sous-classes restent exactement équilibrées. Le modèle glouton testé s’arrête donc avant de rendre l’interaction détectable. Ce n’est pas une affirmation sur tous les arbres ou l’apprentissage du marché. C’est un **contrôle positif** pour un décodeur qui doit reconnaître une syntaxe composée : si la représentation et le modèle ne passent pas ce test synthétique, un mauvais backtest ne réfute pas ce type d’interaction. Inversement, réussir à retrouver une cible construite ne dit rien sur la présence d’un tel signal dans BTC. Pour un pilote marché, choisir à l’avance trois clauses interprétables et comparer un bloc d’ordre trois parcimonieux au même budget sans cette interaction et à un témoin conservant les marges. Aucun fit ni score BTC.
