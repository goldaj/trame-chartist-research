# D1-766 · RANGESWAP

**53,614 % à la minute sur 1 826 jours**, contre **54,521 % pour TWIN** (−0,907 point, IC 95 % par blocs mois [−1,779 ; −0,122]). Le premier double franchissement ordonné de l'heure précédente dégrade ce pilote exploratoire, malgré 1 622 fermetures (88,8 % des jours). Le témoin à cinq minutes couvre 1 612 jours et obtient 54,106 %. À la minute, l'ordre masqué donne 53,673 %, et une seule touche 53,478 % ; tous sont sous TWIN avec le TRAIN long. L'ordre masqué à 54,758 % en TRAIN court n'est qu'un meilleur score nominal parmi les témoins.

TRAIN 2013–16 : 1 441 jours, score à la minute supérieur de 0,965 point à 2015–16 (711 jours, 52,649 %), mais insuffisant pour battre le repère. Quelque 9,20 heures de journée jusqu'à la fermeture minute moyenne, contre 9,28 à cinq minutes et 1,56 pour une seule touche. Une double touche sur la même barre censure l'ordre pour la paire en cours ; on peut néanmoins prendre la première paire ultérieure non ambiguë. Ce test n'infère jamais l'ordre intrabougie. L'intervalle négatif concerne le test prévu, pas toutes les autres segmentations. Réserve 2022–26 fermée.

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/rangeswap_d1_766.py)

```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/rangeswap_d1_766.py local_rangeswap
```
Deux répliques identiques pour les agrégats et les prédictions conservées en privé. Fixtures : double franchissement, indétermination sur une seule barre, préfixe ouvert et fermeture invariante au suffixe.
