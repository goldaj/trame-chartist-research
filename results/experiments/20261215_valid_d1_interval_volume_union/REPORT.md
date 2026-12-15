# VALID : volume et intervalles donnent des corrections distinctes, mais le vote ne les récupère pas

Même TWIN, mêmes jours, réponses, seuils et sorties originales. Les deux modules sont épinglés par empreinte Git et rejoués, sans nouveaux hyperparamètres. Chaque menu compte TWIN plus deux variantes. L’oracle peut changer chaque jour avec la réponse ; le consensus n’utilise que l’accord des deux variantes, et ne bascule que si elles contredisent TWIN ensemble.

| Année | TWIN | Oracle volume+intervalles | Oracle volume+tronc | Oracle tronc+intervalles | Consensus volume+intervalles |
|---|---:|---:|---:|---:|---:|
| 2019 | 52,50 % | 66,38 % | 60,89 % | 62,89 % | 52,42 % |
| 2020 | 56,65 % | 65,26 % | 64,47 % | 62,81 % | 59,45 % |
| 2021 | 55,70 % | 64,18 % | 61,70 % | 62,28 % | 55,44 % |

Volume+intervalles corrige potentiellement 51/32/31 erreurs TWIN. Parmi elles, la grammaire apporte 24/8/10 corrections que le volume n’a pas, et le volume en apporte 18/13/10 que la grammaire n’a pas. Le tronc en quatrième branche n’ajoute que deux réparations, toutes en 2020 (oracle 65,82 % cette année). **Cette extension est réellement complémentaire sur ces trois lots, mais le résultat est rétrospectif.**

Le consensus volume+intervalles fait 11 réparations et une dégradation en 2020, sur 12 bascules ; borne inférieure obligatoirement interprétée sur ce lot exploratoire **56,78 %**. En 2019 et 2021, il ne bat pas TWIN. Les 23/22/15 écarts tolérés par l’oracle pour atteindre 60 % sont calculés en commençant par les erreurs de plus faible poids, pas un budget assuré pour un vrai modèle. Il reste à identifier les corrections propres à chaque expert avec des signaux disponibles au moment de la décision, plutôt qu’à garder leur seul accord.

[Protocole](PROTOCOL.md), [code](check.py), [métriques](metrics.json). Depuis le dossier des entrées gelées, exécuter `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py PATH_VOLUME PATH_INTERVALS`, où les deux derniers chemins pointent respectivement aux scripts [volume](../20261215_d1_signed_rank_price_volume_ablation/check.py) et [intervalles](../20261215_d1_interval_relation_grammar/check.py). Aucun résultat par cas ou réserve 2022–26.
