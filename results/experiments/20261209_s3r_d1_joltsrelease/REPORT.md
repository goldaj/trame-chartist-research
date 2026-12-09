# D1-677 · JOLTSRELEASE — baisse le premier jour, rebond nominal au jour décalé

55 éditions ordinaires appariées, pendant 2017–21 ; deux coefficients par bras gelés à partir de 20 annonces pré-2017. Le label TRAIN concorde sur 20/20 cas principaux et 20/20 cas décalés entre la clôture H1 à minuit et le fichier de bougies quotidiennes. L'édition connue au premier minuit suivant l'annonce ne sert à prédire que le mouvement **après** ce minuit.

| Exactitude équilibrée | Origine principale, 55 cas | Origine +1 jour, 55 autres cas |
|---|---:|---:|
| TWIN | 61,364 % | 45,491 % |
| Révisions de niveau relatif | 56,818 % | 52,188 % |
| Révisions de taux | 59,848 % | 45,491 % |
| Témoin édition précédente | 57,576 % | 43,369 % |

La recette principale corrige 4 décisions, en dégrade 6, soit **−4,55 points** versus TWIN sur annonces, IC 95 % par trimestre **[−19,00 ; +10,41] points**. À +1 jour, 8 corrections et 4 dégradations : **+6,70 points**, intervalle **[−5,56 ; +18,23]**. Brier principal 0,237056 vs TWIN 0,237672 ; la petite baisse de perte ne sauve pas le score binaire. Les deux tests ont des origines et références différentes. Sur les **1 826 jours**, repli compris, 54,402 % au premier horaire quotidien, 54,766 % dans le témoin retardé, et **54,521 % pour TWIN**. Le résultat retardé est nominal et ne justifie aucune promotion. Son ampleur observée repose sur très peu de changements.

Mêmes contrôles que [H1-761](../20261209_s3r_exotic_joltsrelease/REPORT.md), avec garde stricte à minuit et décalage testé à +1 jour. Dates et sources dans le corpus épinglé, code et réexécutions identiques octet pour octet ; aucun résultat individuel publié. Aucune réserve ni ordre.

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.joltsrelease_d1_677 daily677/a
python -m research.token_grammar.joltsrelease_d1_677 daily677/b
cmp daily677/{a,b}/metrics.json
cmp daily677/{a,b}/private_predictions.npz
cmp daily677/{a,b}/selection.json
```
