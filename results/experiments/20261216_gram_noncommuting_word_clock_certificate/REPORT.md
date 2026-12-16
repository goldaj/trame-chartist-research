# GRAM — Le premier symbole d’une pile dépend de l’ordre supposé dans la bougie
Sur **4 096** chemins synthétiques de six paquets où prix et volume émettent chacun une lettre signée, l’ordre interne de chaque paquet est inconnu. On préserve l’ordre des bougies et essaie les 64 orientations internes de chaque chemin.

- **0/4 096** chemins certifient le premier symbole, le dernier symbole ou le mot entier. La longueur ne reste invariante que pour **4/4 096**.
- Les deux soldes signés sans ordre sont invariants dans **4 096/4 096** cas. C’est le repli vérifiable à cette granularité.
- Si l’on révèle l’ordre réel des **deux premiers** paquets (information supplémentaire dans le banc d’essai), **12 832/16 384 soit 78,32 %** des préfixes renseignés certifient le premier symbole sans connaître les quatre autres ordres.

Le [test H+1 parent](../20261215_h1_noncommuting_price_volume_word/REPORT.md) imposait P avant V comme convention d’encodage, pas comme chronologie observée. Le présent audit n’invalide pas son calcul ; il interdit de lire sa pile comme un ordre de transactions mesuré. Les résultats ne couvrent que les cas synthétiques à deux lettres non nulles par paquet. En marché, séparer explicitement convention, ordre effectivement observé et repli aux soldes. Aucun nouveau backtest ni score prédictif.

Rejeu `node check.mjs`. [Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](metrics.json).
