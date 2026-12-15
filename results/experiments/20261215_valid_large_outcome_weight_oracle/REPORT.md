# VALID — Pondérer les grands mouvements ne fournit pas de corrections uniques au-delà du hasard

Par rapport au menu TWIN + poids égaux + petits mouvements renforcés + grands mouvements figés, la version qui insiste sur les grands mouvements déjà clos ajoute :

| Année | Bascules distinctes | Réparations uniques | Gain avec réponses | P95 du hasard apparié |
|---|---:|---:|---:|---:|
| 2020 (366 jours) | 6 | 1 | +0,323 point | +1,205 point |
| 2021 (365 jours) | 11 | 5 | +1,364 point | +2,166 points |

Les 4 096 tirages conservent mois, sens de TWIN, moitié de marge (médiane TRAIN) et couverture par les témoins. 88,0 % et 76,5 % des témoins font au moins aussi bien. Le plafond de l’ensemble du menu (82,35 % / 77,72 %) dépend des vraies réponses : **aucun score prédictif de ce niveau**.

Découpage **après résultat** : en 2021, la stratégie fait 51,46 % contre 54,47 % pour TWIN sur les 274 jours à mouvement >1 %, et 46,09 % contre 59,28 % sur les 91 autres jours. Le recul ne se limite donc pas à un seul sous-groupe, et le découpage ne peut pas guider la prévision d’un jour encore ouvert. En 2020, contre la mise à jour à poids égaux, pondérer les grands jours fait moins bien dans les deux classes. Priorité à une information réellement différente et observable, pas à une nouvelle valeur du poids sur 2020–21.

Aucun nouvel ajustement ; les décisions du [parent épinglé](../20261215_d1_prequential_outcome_amplitude_weights/check.py) sont rejouées telles quelles. Réserve fermée. Rejeu un fil sous verrou VALID : `PYTHONPATH=. python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
