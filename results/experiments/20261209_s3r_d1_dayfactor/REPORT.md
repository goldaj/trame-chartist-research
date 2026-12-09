# D1-704 · DAYFACTOR

Prévoir séparément les deux prochaines demi-journées à partir des mêmes demi-journées des trois jours passés ne relève pas la direction du jour. Le signe du rendement total observé est pourtant identique à la cible officielle sur les **1 826 jours** : la différence vient de l'architecture, pas d'un changement d'étiquette. À information et Ridge identiques, apprendre deux sorties puis les additionner est la **même chose** que prédire le total (écart max 9,7·10⁻¹⁷, mêmes directions).

| Variante | Exactitude équilibrée | Corrections / dégradations |
|---|---:|---:|
| TWIN | 54,521 % | 0 / 0 |
| Deux demi-journées, horloges alignées | 53,945 % | 47 / 51 |
| Deux demi-journées, horloges permutées | 54,115 % | 55 / 54 |
| Rendement du jour / deux sorties avec toutes entrées | 53,979 % | 55 / 58 |

L'alignement change 43 décisions face à la permutation et 39 face au modèle du jour, sans gain établi. Écart contre TWIN −0,575 point (IC mensuel [−1,593 ; +0,520]), Brier 0,247908 contre 0,247736. Les pertes absolues des deux sous-prévisions, normalisées par la variation disponible, sont 0,161 et 0,171 (somme quotidienne 0,257). Aucune de leurs valeurs réelles n'est fournie au modèle à l'origine.

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/dayfactor_d1.py) · [Métriques et empreintes](metrics.json). Deux lectures identiques (0,54 et 0,51 s) : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar python -m research.token_grammar.dayfactor_d1 daily704/a`, puis `b`. Prédictions individuelles privées, réserve fermée.
