# H1-856 · FOURIERBLEND

Même combinaison de **28 champs** issus des mêmes cinq découpages, mêmes 34 455 heures TRAIN et même support MONITOR de 43 795 heures. Une tête non linéaire à caractéristiques de Fourier (graines 41 et 73, 16 colonnes emboîtées dans les 64) donne :

| Modèle | 16 étapes | 128 étapes | Solution directe |
|---|---:|---:|---:|
| 16 dimensions | 55,602 % | 55,615 % | — |
| 64 dimensions | 55,659 % | **55,653 %** | 55,664 % |
| Ridge, champs d’origine | — | — | 55,623 % |
| CUT sur mêmes origines | — | — | 55,716 % |

Le candidat déclaré 64 × 128 améliore Ridge sur les mêmes champs de **+0,030 point** (IC 95 % par blocs mois [−0,060 ; +0,116]), mais demeure sous CUT de **0,064 point** ; aucun gain établi (IC [−0,173 ; +0,044]). 665 décisions modifiées. L'erreur quadratique TRAIN baisse avec 128 étapes dans chaque largeur ; à largeur 64, ce n'est pas le cas de la métrique de direction. Plus large, plus longtemps ou résolu exactement ne suffit pas avec ces entrées. Aucun résultat n’autorise à généraliser à d’autres données ou architectures.

Temps CPU du décodage seul sur deux répétitions : Ridge 0,019–0,030 s ; lot des deux graines, deux tailles et contrôles Fourier 0,210–0,214 s ; temps de lecture et tokenisation exclus. [Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/fourierblend_h1_856.py) ; deux relectures identiques des métriques et sorties privées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/fourierblend_h1_856.py local_fourierblend
```
