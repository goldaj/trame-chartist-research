# H+1 — Le fixing USDt ne corrige pas CUT

[Protocole](PROTOCOL.md) 3501dfb. Rejouer depuis la racine des archives BTC après le [précontrôle H1](../../../research/trame_parallel/gram_h1_origin_timestamp_guard.py), préparer `data_strict.json` avec [la requête fixée](../20261212_world_usdtusd_community_reference/check.py). Empreinte vérifiée, passage de porte testé seconde par seconde, préfixe invariant. 1 937 heures / 81 fixings TRAIN, 8 759 / 366 sur origines 2021 toutes communes (incluant le dernier fixing 2020 dont le délai le rend admissible en 2021).

| Bras | BA |
|---|---:|
| CUT | 53,813 % |
| Niveau | 53,731 % |
| Variation | 53,709 % |
| Variation + écart absolu (primaire) | 53,706 % |
| Âge/calendrier | 53,553 % |
| Primaire retardé 7 jours | 53,668 % |

Primaire : 39 réparations, 48 dégradations ; −0,107 pp, intervalle hebdomadaire descriptif −0,326 à +0,123 pp. Son écart avec le retard reste incertain, avec Brier légèrement pire que retard (0,248229 vs 0,248199). La référence est quotidienne et agrégée, les heures ne constituent pas autant d'observations indépendantes. Pas de correction du numéraire de PAXG, pas de signal retenu, aucune réserve.
