# D1-441 COUNTERFACT

Changer seulement l'ancre fait changer 16,12 % des lettres à six heures et 9,44 % à douze heures. Les taux réels et décalés coïncident au total, mais au moins un bit diffère sur 678 des 1 706 fenêtres ajustables (39,74 %). Les interactions avec les bits changent 99 décisions contre les lettres seules.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Lettres × stabilité actuelle | 52,927 % | 0,247755 |
| Même modèle, stabilité du jour précédent | 54,631 % | 0,247497 |
| Lettres sans stabilité | 53,843 % | 0,247570 |
| Stabilité seule | 53,877 % | 0,247853 |
| Lettres à ancre médiane | 53,927 % | 0,247685 |
| TWIN | 54,521 % | 0,247736 |

Écart actuel−retardé −1,704 point, IC95 apparié par mois [−2,995 ; −0,299]. Contre TWIN, −1,593 [−3,485 ; +0,252]. La stabilité mesurée distingue bien des fenêtres, mais n'aide pas le bras préspécifié. Les +0,110 point du témoin retardé sur TWIN ne constituent pas une validation ; ce contraste n'était pas la cible et il faudrait le préspécifier sur un lot indépendant.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/counterfact_d1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli TWIN conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/counterfact_d1.py daily441/a` ; répéter avec `daily441/b` et comparer les fichiers.
