# H1-757 · ERRORCOVSEAL

Pondérer les grammaires d'après leurs erreurs pré-2017 améliore le Brier interne (0,251832 contre 0,256473 en poids égaux), mais **dégrade la direction sur 2017–21**. La matrice est le second moment non centré des erreurs, pas leur covariance centrée ; elle inclut les biais. Les poids gelés concentrent **88,46 %** sur les corps/mèches, **11,54 %** sur les rangs, zéro ailleurs. Le témoin sans termes croisés reste à environ 25 % par bras. Le résultat interne a servi à ajuster les poids : ce n'est pas une validation.

| Variante | Exactitude équilibrée | Brier |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Pondération appariée | 50,772 % | 0,250583 |
| Matrice diagonale | 54,002 % | 0,250607 |
| Équipondérée | 54,011 % | 0,250615 |
| Rangs seuls | 54,967 % | 0,249944 |

La pondération perd **4,942 points** sur CUT (IC 95 % mensuel [−5,614 ; −4,253]) et **3,239 points** sur la même fusion équipondérée ([−3,822 ; −2,700]). 8 866 corrections, 10 565 dégradations. La sélection améliore très légèrement le Brier vis-à-vis de l'équipondération sur MONITOR, pas la décision à seuil pré-2017. Ne pas interpréter la comparaison contre CUT comme strictement à budget égal : CUT actualise selon son protocole ; les quatre bras de cet essai sont gelés. L'équipondération et la diagonale sont les témoins directs de la pondération.

34 320 prévisions internes de H1-719, ajustement des quatre candidats sur 43 811 origines strictement antérieures à 2017, dernière clôture de TRAIN 31 décembre 2016 à 03 h UTC ; 43 800 origines de MONITOR, sans remplacement. H1-720 et H1-724 suggéraient déjà que le bon score de corps/mèches pouvait venir de l'alignement des niveaux moyens plutôt que de discriminations par cas ; la nouvelle règle de pondération ne résout pas ce problème. Deux replays identiques ; protocole, source et choix scellés dans les agrégats. 2022–26 non ouverts. 

```sh
export PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.token_grammar.errorcovseal_h1_757 exotic757/a
python -m research.token_grammar.errorcovseal_h1_757 exotic757/b
cmp exotic757/{a,b}/metrics.json
cmp exotic757/{a,b}/selection.json
cmp exotic757/{a,b}/private_predictions.npz
```
