# D1-783 · CDFOPPOSE

Les distributions de clôtures des deux demi-heures semblent se déplacer en sens opposés selon qu’on compte les bougies négociées ou qu’on les pondère par leur volume, aux trois niveaux testés. Cette coupe ferme dans **240 des 1 826 jours** (13,1 %). Elle obtient **54,470 % contre TWIN 54,521 %**, soit −0,051 point (IC 95 % par blocs mois [−0,749 ; +0,573], 28 décisions changées). Aucun gain établi.

| Même MONITOR | Fermetures | Direction équilibrée, TRAIN long |
|---|---:|---:|
| Trois niveaux, déplacements opposés, M1 | 240 | 54,470 % |
| Niveau médian seul, M1 | 390 | 54,292 % |
| Trois niveaux, déplacements de même sens, M1 | 1 825 | 53,631 % |
| Trois niveaux, déplacements opposés, M5 | 160 | 54,131 % |
| TWIN | — | 54,521 % |

Le nombre d'émissions baisse bien avec la contrainte aux trois niveaux sans garantir de meilleur décodeur. À la minute, le candidat passe de 54,275 % à 54,470 % en remontant à 2013, gain seulement nominal. Le témoin médian avec historique court a le meilleur score ponctuel de ce lot (54,927 %), mais ce n’est ni le candidat primaire ni un nouveau repère. Les niveaux échantillonnent la fonction de répartition ; on ne conclut ni sur toute la courbe ni sur le profil exact des transactions.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/cdfoppose_d1_783.py). Deux sorties identiques (agrégats et prédictions privées). Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/cdfoppose_d1_783.py local_cdfoppose
```
