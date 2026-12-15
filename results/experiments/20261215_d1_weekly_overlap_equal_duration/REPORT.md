# J+1 — Le recouvrement augmente l’accord, pas la précision

Même durée de sept jours pour les trois fenêtres lentes. Le lecteur A va jusqu’au lundi 00 h UTC et réemploie le dernier jour le lundi ; B décale les deux bornes d’un jour seulement le lundi pour supprimer le recouvrement ; C garde systématiquement la fin passée à dimanche 00 h UTC. Les trois lecteurs utilisent les mêmes origines BTC admissibles et le même modèle.

| Période | TWIN | Produit A | Produit B | Produit C | Accord des signes le lundi A → B |
|---|---:|---:|---:|---:|---:|
| 2018–19 (730 j) | 51,32 % | 45,78 % | 45,78 % | 46,80 % | 46,67 → 44,76 % (105 lundis) |
| 2020–21 (731 j) | 56,32 % | 52,37 % | 52,37 % | 52,37 % | 50,96 → 41,35 % (104 lundis) |

Le score directionnel est identique entre A et B sur les deux lots. Le décalage permanent ne fait pas mieux de façon établie (ancien +1,02 point vs A, IC [−1,47 ; +3,25], récent nul). L’accord géométrique change sensiblement quand on enlève le morceau partagé, sans faire apparaître un gain prédictif ; ne pas prendre l’accord pour deux sources d’information indépendantes. Les marges seules donnent le même score récent et un écart ancien incertain.

Conserver le témoin à durée égale pour les prochains tests multi-échelles. Cette comparaison ne prouve pas une causalité de marché du désaccord ; déplacer la fenêtre change aussi sa fraîcheur. Ni réserve 2022–26 ni test d’ordres. [Protocole avant fit](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
