# J+1 · Prédire les six combinaisons n'améliore pas la direction

Garder le signe final dans le modèle de franchissement ne débloque pas de gain directionnel. Les six classes sont représentées sur les 1 092 jours TRAIN (minimum 48). Le classifieur n'utilise **jamais** le franchissement réalisé pour prévoir : il somme les probabilités des trois classes « hausse ».

| Précision équilibrée sur mêmes origines | 2020, 366 jours | 2021, 364 jours |
|---|---:|---:|
| TWIN | 56,70 % | 55,84 % |
| Modèle binaire | 54,72 % | 55,85 % |
| Pont constant précédent | 55,40 % | 55,02 % |
| Six classes conjointes | 55,52 % | 54,76 % |
| Six classes, franchissement permuté en TRAIN | 55,04 % | 55,31 % |

Le classifieur joint perd 1,18 puis 1,08 point face à TWIN (IC95 % par mois −3,24/+0,74 et −4,17/+1,35 points). Son Brier avec TWIN passe de 0,24293 à 0,24237 en 2020, mais de 0,24999 à 0,25025 en 2021 : ni gain directionnel ni amélioration probabiliste répliquée. Le témoin permuté fait mieux sur 2021. Ne pas retoucher les seuils ou les classes sur ces périodes. Cela ne réfute pas d'autres types d'objectifs auxiliaires à données distinctes.

Rejeu du [pilote précédent](../20261215_d1_first_cross_bridge/REPORT.md), même garde de clôture UTC, même filtre de cohorte historique. Les trois fixtures du précontrôle UTC et le test de mutation du futur passent, sans ouvrir de réserve. Exécuter `python check.py <racine archive Bitstamp> <prédictions TWIN> <lecteur Bitstamp> <décodeur duels> <pilote pont>` avec les trois scripts publics épinglés dans le [code](check.py). [Protocole](PROTOCOL.md) · [Métriques](metrics.json).