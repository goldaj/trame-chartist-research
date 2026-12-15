# H1 · La surprise fraîche de financement ne se répète pas

Sur BTC/USD Bitstamp, modèle ajusté en 2020 sur **2 142 heures admissibles** et gelé avant 2021. Après appariement des deux échéances de financement BTC/ETH Binance et maturation à l’horodatage le plus tardif plus une heure, les deux premières heures restent actives. Comparaison sur deux lots complets de 4 344 et 4 415 heures (1 086 et 1 104 heures admises avant repli à CUT). Le témoin à trois heures supplémentaires change de plage conventionnelle, sans interprétation en « heure de marché cachée ».

| Bras | 2021 S1 | 2021 S2 |
|---|---:|---:|
| CUT | 52,643 % | 54,962 % |
| Calendrier ou calendrier + taux | 52,668 % | 54,849 % |
| Rangs frais | 52,693 % | 54,895 % |
| Rangs à +3 h | 52,373 % | 55,054 % |
| Rangs frais, désaccord certifié | 52,596 % | 54,916 % |

Le vrai état frais change 52 puis 47 décisions (27/25 et 22/25 réparées/dégradées). IC95 contre CUT [−0,320 ; +0,457] puis [−0,338 ; +0,206] point, pas de gain répliqué. Le certificat existe dans 154/134 heures mais ne cible pas mieux les erreurs. Aucun score n’atteint 60 %, aucun résultat de stratégie perpétuelle ni prix diffusé.

Rejouer au sein du corpus pré-2022 avec `OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python check.py chemin/d1_funding_paired_surprise/check.py`. Le code épinglé fournit les contrôles d’empreintes des deux flux; maturation et repli vérifiés. Réserve fermée.
