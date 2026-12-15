# H1 : chercher 24 origines analogues accroît les décisions, pas leur précision

Le décodeur utilise les 24 plus proches **origines horaires** de TRAIN, pas 24 journées distinctes. Les champs constituent chacun deux trajets de 24 heures ; on conserve l’horizon H+1. Une seule distance et un seul K, mêmes résidus CUT, mélanges et seuils. Incertitude estimée par blocs mensuels sur 17 520 heures.

| Décodeur | 2020 | 2021 | Total | Brier |
|---|---:|---:|---:|---:|
| CUT local | 56,830 % | 53,807 % | 55,308 % | 0,246232 |
| Ridge, récurrence alignée | 56,776 % | 53,565 % | 55,158 % | 0,246323 |
| Voisins, récurrence alignée | 55,494 % | 52,997 % | 54,235 % | 0,248277 |
| Voisins, témoin déphasé | 55,343 % | 53,146 % | 54,239 % | 0,248545 |
| Voisins, retours anciens conventionnels | 55,166 % | 53,668 % | 54,407 % | 0,248036 |

L’analogie alignée modifie **3 227 prévisions** par rapport à CUT (1 521 corrections, 1 706 dégradations) contre seulement 302 pour ridge sur les mêmes cinq champs. Le score perd −1,07 point face à CUT (IC [−1,61 ; −0,52]) et −0,92 point face au ridge (IC [−1,48 ; −0,39]). Avec 4 242 directions différentes entre les deux variantes de phase, les scores restent presque identiques ; l’IC du différentiel traverse zéro. **Cet algorithme fournit davantage de diversité mais elle n’est ni mieux orientée ni mieux calibrée.** Un diagnostic d’oracle peut plus tard quantifier ses réparations propres ; inutile de promouvoir ce décodeur en l’état.

[Protocole](PROTOCOL.md), [code de replay](check.py), [métriques](metrics.json). Égalité des distances départagée chronologiquement, répliques par lots, valeurs bornées. Même dossier d’entrées gelées, `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py`. Référence globale CUT 55,714 % séparée ; aucune réserve ouverte ni publication par cas.
