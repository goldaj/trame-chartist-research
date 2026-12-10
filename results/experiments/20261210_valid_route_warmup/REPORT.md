# VALID · Quatre jours d’amorçage ne reproduisent pas tout ROUTESHAPE
Sur 5 478 horloges H1 communes de 2017–21 (une sur huit), on compare le dernier mot produit à l’identique par un flux continu et par un parseur redémarré à chaque origine. Le flux de référence reprend H1-943 depuis 2013. Aucun label directionnel n’est chargé.

| Historique avant redémarrage | Mot différent du flux continu |
|---:|---:|
| 6 h | 83,57 % |
| 12 h | 58,84 % |
| 24 h | 35,80 % |
| 48 h | 13,55 % |
| 96 h | 2,01 % |

Après 96 h, le mot diffère encore dans 110 cas, dont 82 écarts d’âge du dernier mot et 58 d’identité de la règle (les ensembles se recouvrent). L’absence de différence sur le reste de ces origines ne prouve pas une durée de convergence universelle. La règle limite chaque fragment à six lettres, **pas** la durée de dépendance de l'état de routage. Pour réutiliser cette grammaire, il faut conserver l’état entre deux lots et rendre les redémarrages explicites, ou valider une grammaire bornée séparément. Ce diagnostic ne réhabilite pas le score inférieur à CUT ; aucun entraînement ni nouvelle cible.

[Protocole](PROTOCOL.md) · [Code](../../../research/trame_parallel/valid_route_warmup.py) · [Agrégats](metrics.json). Deux exécutions identiques, corps calculés sur l’historique pré-2022 épinglé, aucune réserve ni prévision par cas. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=. python research/trame_parallel/valid_route_warmup.py`.
