# D1-810 · SPLITBUDGET

**Augmenter le nombre de feuilles ou la durée des arbres n’améliore pas J+1 sur cette représentation.** Les grammaires M1 et leurs champs restent gelés : scores différents viennent du modèle et de ses données d’entraînement, pas d’un nouveau découpage.

| Capacité des arbres | 1 itération | 20 itérations | 80 itérations |
|---|---:|---:|---:|
| Maximum 3 feuilles | 54,012 % | 52,409 % | 52,139 % |
| Maximum 15 feuilles | 53,766 % | 51,461 % | 51,622 % |

TRAIN long : 1 441 jours, mêmes 1 826 dates d’évaluation pour toutes les variantes. TWIN reste à 54,521 %, Ridge sur les mêmes champs à 52,324 %. Le contraste principal 15×80 contre Ridge vaut −0,702 point (IC95 % par mois [−2,921 ; +1,593]) ; par rapport à TWIN, −2,898 points [−5,552 ; −0,383]. Le Brier monte à 0,251644 contre 0,247736, et 609 décisions changent. Les 80 pas font nominalement un peu mieux que 20 à 15 feuilles et moins bien à 3 feuilles ; aucun effet général de durée n’en découle. Avec 711 jours de TRAIN 2015–16, le 15×80 descend à 50,267 %. Remonter plus loin n’a donc pas suffi à battre la référence, même si ce modèle fait moins mal sur le TRAIN long.

[Protocole avant exécution](PROTOCOL.md) · [Code](../../../research/token_grammar/splitbudget_d1_810.py) · [Métriques et empreintes](metrics.json). scikit-learn 1.8.0, Python 3.12.16 ; deux répliques identiques avec BLAS mono-thread, environ 16–17 s CPU et lecture comprises par réplication. Prédictions individuelles privées, réserve 2022–26 fermée. Depuis la racine :

```sh
PYTHONPATH="$PWD/deps:$PWD:$PWD/research/token_grammar" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/splitbudget_d1_810.py /tmp/trame-splitbudget
```
