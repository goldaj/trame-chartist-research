# H1-94 · HURDLE

**55,671 % contre 55,714 % pour CUT**. Modéliser le mouvement et la hausse conditionnelle séparément ne donne pas un meilleur score de direction. Les 49 clôtures parfaitement plates (0,11 % des 43 800 origines) sont toutes conservées et traitées comme non-hausses. Cinq plis annuels 2017–21, embargo de 20 h. 2022–26 fermées.

| Variante | BA | Brier |
|---|---:|---:|
| Constante TRAIN | 50,000 % | 0,249876 |
| ORBIT-4 + heure | 55,011 % | 0,246913 |
| PIVOT whole | 55,543 % | 0,245599 |
| CUT direct | 55,714 % | 0,245642 |
| HURDLE, deux branches | 55,671 % | 0,245643 |
| Fréquence fixe de mouvement | 55,652 % | 0,245645 |
| Étiquettes de mouvement permutées dans TRAIN | 55,594 % | 0,245644 |

HURDLE – CUT : −0,043 point, IC mensuel apparié 95 % −0,075 à −0,012 point (1/5 années). HURDLE – fréquence fixe : +0,020 point (−0,098 à +0,132; 2/5). HURDLE – mouvement permuté : +0,078 point (−0,042 à +0,195; 3/5). La cible de mouvement est trop rarement négative pour en tirer un résultat général de direction sur cet essai.

[Protocole avant exécution](../../../research/s3r_exotic/PROTOCOL_94_HURDLE.md) : `1fd012ccbcd36a24a89cfc2d56fe9d770b93b0d8`. Tests synthétiques : composition de probabilités et bornes, prévalence invariante à la permutation, aucune exclusion de SCORE et ajustement invariant aux labels futurs. Deux exécutions CPU monothread : mêmes JSON et NPZ privé octet pour octet. [Empreintes et agrégats](metrics.json) ; reproduire avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.hurdle --manifest input-manifest.json --out exotic94`. Aucun prix ou cas unitaire publié.

**Suite** : tester une décomposition non dégénérée, déplacement faible ou fort, seuil de taille appris uniquement de TRAIN. Recomposer la hausse stricte à partir des deux branches et évaluer toutes les mêmes origines.
