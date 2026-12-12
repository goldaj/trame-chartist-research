# D1 — Choisir entre ces deux sorties exige les 27 corrections parfaites

Pas de prix de cotation lu, aucune règle ajustée. Uniquement les prévisions gelées, leurs issues BTC/USD pré-2022 et le **scénario de calendrier** du pilote. Hors du support commun, même l’oracle garde TWIN.

| Origines | TWIN | Plafond avec oracle | Réparations (non-hausses / hausses) | Dégradations (non-hausses / hausses) |
|---|---:|---:|---:|---:|
| 2018, 365 jours | 50,104 % | **57,788 %** | 13 / 15 | 18 / 16 |
| Jan.–oct. 2019, 304 jours | 51,586 % | **60,155 %** | 6 / 21 | 13 / 16 |

Pour atteindre 60 % sur le deuxième lot, il faut sélectionner **les 27 réparations sur 27 et éviter chacune des 29 dégradations**. La marge de 0,155 point en cas d’oracle parfait est inférieure au poids de la moindre erreur supplémentaire, même dans la classe majoritaire. Sur 2018, même l’oracle ne suffit pas. Ce sous-lot n’est pas le repère canonique TWIN de 1 826 jours et ne contredit pas l’oracle calculé sur celui-ci. Pour ce pilote de tri, l’essai sur cotations doit être lu comme un test d’apport marginal, **pas** comme une route crédible vers 60 % sous cette contrainte. Chercher aussi des représentations capables de corriger les erreurs communes des deux sorties sur des jours où elles sont d’accord. Aucun changement de lot ou de protocole existant.

`OPENBLAS_NUM_THREADS=1 python check.py`, [helper des plages](../20261212_world_best_bids_metadata_decoder/check.py) renommé `source_input.py`. [Protocole](PROTOCOL.md). Aucun score sur données de cotation ni réserve.
