# D1 — Choisir un dissident selon ses dernières réussites ne rend pas le vote stable

| Bras | 2020, 366 jours | 2021, 365 jours |
|---|---:|---:|
| TWIN local | 56,652 % | **55,698 %** |
| Vote de trois experts | **62,675 %** | 52,073 % |
| Mémoire des six désaccords comparables précédents | 61,319 % | 52,367 % |
| Même règle avec sept jours de retard | 62,353 % | 52,154 % |

La mémoire instantanée crée 6 nouvelles erreurs pour 1 correction en 2020 ; en 2021, 17 corrections pour 16 dégradations face à la majorité. Le 61,319 % de 2020 est une variante du vote déjà signalé à 62,675 %, avec une borne basse par blocs à **57,008 %**, pas une nouvelle percée. La fenêtre expire après 120 jours ; le témoin sélectionne le même intervalle sept jours plus tôt. Le gain de 0,29 point sur le vote en 2021 ne rattrape pas TWIN. Il ne faut pas sélectionner selon l’année une règle ou son témoin.

Contrôles de clôture UTC et d’expiration passés. La mutation de toutes les réponses du dernier lot ne modifie aucun choix jusqu’à sa première prévision. Aucun accès à la réserve ni entraînement d’un nouveau modèle. Reproduction : `PYTHONPATH=. python check.py frozen_pressure.py . frozen_parent.py frozen_loader.py`, mêmes références que [l’oracle trois modèles](../20261216_valid_j1_volume_precedence_oracle_increment/REPORT.md). [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
