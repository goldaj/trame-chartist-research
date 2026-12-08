# H1-528 YEARJURY

Le décodeur apprend séparément selon l'année historique, puis agrège les corrections pour neutraliser un éventuel régime extrême. Sur 25 536 heures ajustables, entre trois et cinq années contribuent et 1 544 heures (6,05 %) ont des avis contradictoires. La médiane change 416 décisions face à CUT : 198 corrections et 218 dégradations.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Médiane des corrections | 55,670 % | 0,245633 |
| Moyenne par année | 55,662 % | 0,245636 |
| Moyenne pondérée par effectif | 55,654 % | 0,245643 |
| Ridge sur l'union | 55,644 % | 0,245648 |
| Dernière année seule | 55,606 % | 0,245615 |
| CUT | 55,714 % | 0,245642 |

Écart médiane−CUT −0,044 point, IC95 apparié par mois [−0,132 ; +0,041] ; contre moyenne +0,008 [−0,056 ; +0,070]. Aucune amélioration établie sur la cible. La pondération de l'année peut changer la calibration sans que cela améliore la direction au même seuil.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/yearjury_h1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli CUT conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/yearjury_h1.py exotic528/a` ; répéter avec `exotic528/b` et comparer les fichiers.
