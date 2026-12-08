# H1-530 VENUEPHRASE

Le premier désaccord de signes dans un bloc de huit heures ouvre une clause. Sur 36 583 fenêtres ajustables, 41,56 % des blocs ouvrent une clause ; 17,78 % de tous les blocs convergent une heure plus tard vers le signe initial Binance, 16,14 % vers Bitstamp. Cela n'établit aucune avance de réception ni avantage d'une place. Le déphasage fait ouvrir presque tous les blocs (99,77 % en rotation, 99,84 % en décalage d'une heure) : ces témoins conservent les marges, pas la fréquence de l'événement. Les clauses font changer 428 décisions contre marges.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Clause inter-places réelle | 55,672 % | 0,245596 |
| Rotation | 55,636 % | 0,245609 |
| Décalage d'une heure | 55,709 % | 0,245602 |
| Marges seules | 55,674 % | 0,245596 |
| CUT | 55,714 % | 0,245642 |

Écart réel−CUT −0,042 point, IC95 apparié par mois [−0,189 ; +0,105] ; réel−marges −0,002 [−0,107 ; +0,096]. La fréquence de désaccord constitue un contrôle d'identité temporelle, pas ici un gain de prévision. Un contrôle futur pourrait garder les ouvertures et délais strictement identiques et permuter seulement l'issue au sein du passé, plutôt que de fabriquer de nombreux désaccords.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/venuephrase_h1.py). Bitstamp et Binance pré-2022 ; plis mensuels, seuil et repli CUT conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/venuephrase_h1.py exotic530/a` ; répéter avec `exotic530/b` et comparer les fichiers.
