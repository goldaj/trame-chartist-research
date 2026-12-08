# H1-496 ALIASCLOCK — diversité effective des anciens essais H+1

Sur 495 cycles antérieurs, **278** archives sont strictement alignées sur les 43 800 origines de CUT : 90 nomment le repère `base`, 78 `cut`, 110 `additive`. L’exactitude des dates, étiquettes, seuils et du vecteur CUT est contrôlée, sans alignement partiel. 124 cycles n'ont pas de fichier au chemin retenu, 26 n'ont pas toutes les clés et 67 ne fournissent pas de référence égale à CUT sous ces trois noms. Les copies de CUT et des probabilités du témoin constant (176) sont écartées.

| Unité comptée | Nombre |
|---|---:|
| Variantes et témoins comparables hors copies de référence | 1 157 |
| Vecteurs de probabilités distincts à l'octet | 987 |
| Vecteurs distincts à 12 décimales | 984 |
| Suites de décisions distinctes | 974 |
| Classes de décisions présentes dans plusieurs cycles | 30 |

La classe la plus partagée apparaît dans 69 cycles ; cinq bras ont des probabilités différentes de CUT et les mêmes décisions. Au moins un bras diffère de CUT sur **40 842 heures (93,25 %)** ; à l'heure médiane, seuls trois bras bruts en diffèrent. On ne compte ici ni les grammaires uniques ni les jours où le changement serait correct. Les nombres ne sont pas strictement comparables à D1-409, qui conservait les témoins constants autres que copies de TWIN. Aucun nouveau score : CUT reste à **55,71 %**.

[Protocole](PROTOCOL.md), [statistiques et empreintes](metrics.json), [code](../../../research/token_grammar/aliasclock_h1.py). Tests : tolérance nulle pour dates, seuils et référence ; décision distincte malgré arrondi identique autour du seuil. Deux agrégats identiques à l'octet ; pas de vecteur publié, réserve fermée.

```sh
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python research/token_grammar/aliasclock_h1.py exotic496/a
```
