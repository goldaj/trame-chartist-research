# J+1 — Le déplacement du flux acheteur ETH/BTC ne bat pas TWIN

| Direction équilibrée BTC/USD | 1er semestre 2021 (181 j) | 2e semestre 2021 (184 j) |
|---|---:|---:|
| TWIN | **56,95 %** | **54,48 %** |
| Flux ETH/BTC agrégé sur les deux plages | 51,26 % | 54,30 % |
| Contraste des plages du jour précédent | 51,35 % | 52,37 % |
| Contraste des deux dernières plages éligibles | 50,30 % | 53,22 % |
| Recalibration sans source | 52,96 % | 53,42 % |

Le candidat perd **6,65 et 1,26 points** contre TWIN (IC descriptifs [−14,20 ; +0,18] et [−3,92 ; +1,89], seulement six blocs mensuels par lot). Il corrige quatre cas et en abîme seize, puis dix et treize. Sur support commun (173 et 178 jours) il reste derrière **51,45/53,32 %** contre **58,41/54,61 %**. Le flux agrégé est moins mauvais dans les deux lots, sans dépasser le repère. La petite baisse de Brier n'existe que dans le premier semestre.

Même archive officielle que le [pilote H+1](../20261215_h1_ethbtc_aggressor_flow/REPORT.md), 24 ZIP vérifiés et sept clôtures atypiques refusées. Huit heures de garde avant l’origine et aucun prix ETH/BTC ajouté ; termes exacts des plages et tests de troncature codés. Le précontrôle UTC indépendant passe et aucun cas réservé n’a été scoré. Rejouer avec `PYTHONPATH=. python research/trame_parallel/valid_midnight_marker.py`, puis `flock -n ../d1-cycle.lock env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. python check.py base.py ethphase_sources`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats et empreintes](metrics.json).
