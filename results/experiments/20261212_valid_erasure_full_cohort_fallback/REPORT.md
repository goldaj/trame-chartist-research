# J+1 : 57,08 % sur le semestre complet, sans retirer les jours manquants

[Protocole](PROTOCOL.md) · [Code](check.py) · [Mesures](METRICS.json). Le [pilote](../20261212_d1_source_erasure_asset_pilot/REPORT.md) a produit **60,583 %** sur les 147 jours où les 24 paquets BTC/ETH/PAXG étaient tous disponibles. Ici, on réintègre les **36 jours manquants** et on conserve TWIN sans correction ces jours-là. Modèles, règle de correction et seuil inchangés.

| Cohorte historique 2021 | Jours | TWIN | TWIN + correction lorsqu’elle est disponible |
|---|---:|---:|---:|
| Paquets complets | 147 | 57,806 % | 60,583 % |
| Paquets incomplets | 36 | 44,375 % | 44,375 % |
| Toutes les origines du semestre | 183 | **54,809 %** | **57,081 %** |

31 des 36 jours manquants sont en juillet. **80,33 %** des jours ont le signal multi-actifs ; la différence de score ne vient pas d’un changement du candidat, mais de la composition de la cohorte. Sur le semestre entier, **+2,273 points** contre TWIN (IC apparié mensuel 95 % **−1,686 à +6,180**), toujours neuf corrections et cinq nouvelles erreurs. Brier 0,248999 contre 0,250069. Le gain en direction et les 60 % **ne sont pas établis** sur le semestre complet. C’est le même lot historique élargi, pas un test indépendant.

Pour une prochaine validation, prévoir le repli explicite sans abstention si un paquet manque mais que TWIN est disponible ; rendre aussi compte de la couverture et du score conditionnel. Ne jamais comptabiliser un test évité comme une prévision correcte. Reproductibilité : [dépendances et gels](../20261212_valid_erasure_frozen_pointwise/REPORT.md), déposer également son script sous `point_input.py`, lancer `check.py` avec les deux gels. Aucun poids, cours ou cas publié, aucune réserve ouverte.