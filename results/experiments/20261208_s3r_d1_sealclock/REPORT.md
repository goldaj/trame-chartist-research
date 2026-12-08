# D1-534 SEALCLOCK — émettre une lettre avant la fin de la clause

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/sealclock_d1.py)

La lettre est le signe de quatre votes horaires. Elle devient irréversible quand même les votes restants les plus opposés ne pourraient plus changer son signe. Avec quatre votes ternaires, cette fermeture ne peut anticiper que d'une heure : trois premiers votes unanimement non nuls. Une fixture de mêmes marges et âges échangés distingue la position de cette fermeture ; le suffixe ne peut pas changer un sceau acquis.

Il y a **1 316 / 6 824** clauses scellées tôt (19,3 %), dans 973 jours ajustés sur 1 706. Comparer les âges réels aux mêmes âges décalés change les champs d'âge × signe de 971 jours, mais seulement **35 décisions** sur 1 826.

| Bras | Précision équilibrée | Brier |
|---|---:|---:|
| Âge réel × lettre | 53,546 % | 0,248179 |
| Âge décalé × lettre | 53,817 % | 0,248075 |
| Marges seules | 53,385 % | 0,248096 |
| TWIN | 54,521 % | 0,247736 |

Contre TWIN, −0,975 point, IC mensuel 95 % [−2,580 ; +0,664]. Le scellement est causal et fréquent, mais sa datation ne fait pas mieux que celle du témoin. Replays exacts des agrégats et prédictions privées ; réserve fermée.
