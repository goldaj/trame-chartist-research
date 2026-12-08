# D1-442 CANADAECHO

Le pilote combine l'écho sur 90 jours des changements du taux directeur canadien avec quatre résumés chartistes. Huit changements recoupés dans [D1-434](../20261208_s3r_d1_canadarates/REPORT.md), présents sur 529/1 706 jours ajustables (31,01 %), et 529 jours aussi pour le témoin retardé. Ce ne sont pas 529 événements indépendants. L'écho attend trois jours civils complets après la date effective ; le cache Valet n'atteste pas l'heure historique de réception.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Écho × prix | 52,944 % | 0,248316 |
| Produit, écho retardé de 30 jours | 53,081 % | 0,248215 |
| Fusion additive | 53,402 % | 0,248181 |
| Écho seul | 53,419 % | 0,247901 |
| Prix seul | 53,232 % | 0,248032 |
| TWIN | 54,521 % | 0,247736 |

Les interactions changent 31 décisions vs additif. Écart contre TWIN −1,576 point, IC95 apparié par mois [−3,514 ; +0,219] ; contre additif −0,458 [−1,121 ; +0,145]. Pas d'amélioration établie, et trop peu de changements politiques pour conclure à l'absence de signal dans le taux lui-même.

[Protocole avant examen](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Code](../../../research/token_grammar/canadaecho_d1.py). Bitstamp 2017–21 ; plis mensuels, seuil et repli TWIN conservés, réserve 2022–26 fermée. Fixtures vérifiées. Deux exécutions donnent les mêmes octets pour les métriques et les prédictions privées. Aucun ordre.

Depuis la racine du corpus : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/canadaecho_d1.py daily442/a` ; répéter avec `daily442/b` et comparer les fichiers.
