# Prêt ordinaire SOMA : échéance ≠ nouvelle information

[Protocole](PROTOCOL.md) · [Code](check.py). Rejeu des quatre réponses et empreintes des audits [WORLD](../20261212_world_nyfed_auction_clock/REPORT.md) et [H1](../20261212_h1_nyfed_winter_clock_transfer/REPORT.md). `python check.py <les quatre fichiers JSON d'archive>`.

| Fenêtre 2021 | Éditions admissibles | Origines communes | Origines supplémentaires si échéance conservée |
|---|---:|---:|---:|
| 1–4 juin | 4 | 4 | 2 |
| 4–8 octobre | 4 | 4 | 0 |
| 1–5 novembre | 5 | 5 | 2 |
| 8–12 novembre | 4 | 4 | 3 |

Treize prêts à un jour civil, un à deux jours, trois à trois jours (date de maturité moins date de règlement, pas durée intrajournalière attestée). **7 des 24 origines** à date de maturité conservée se situent après la limite de fraîcheur de 24 h. Ce ne sont ni sept nouvelles enchères ni sept observations indépendantes. La maturité signale une propriété des prêts annoncés, pas un prix à jour ni le maintien de la tension. Le vendredi 8 octobre reste exclu par le filtre d'horloge : son absence ne signifie pas absence de prêt. À l'issue de chaque fenêtre le calcul donne des origines contractuelles potentielles, sans inférer de publication supplémentaire.

Pour le futur pilote : séparer frais/quantités en état frais, âge, et échéance contractuelle annoncée. Comparer à maturité seule, afin de ne pas confondre signal et calendrier. Pas de score directionnel, pas de réserve lue.
