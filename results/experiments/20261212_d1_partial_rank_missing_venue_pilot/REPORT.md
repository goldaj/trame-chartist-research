# J+1 : la frontière certifiée reste sous ses deux témoins

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). **179 jours TRAIN** (32 avec masque simulé), **183 jours MONITOR**. Le modèle du pilote multi-actifs gelé n’a pas été modifié. Chaque jour utilise trois blocs de 8 h déjà clos et les paquets reçus avec une heure de marge.

| Bras sur 183 jours | Historique | Stress (43 jours masqués) | Corrections / erreurs nouvelles, historique |
|---|---:|---:|---:|
| TWIN | 54,809 % | 54,809 % | — |
| Âge du certificat par plateforme | 55,419 % | 55,419 % | 8 / 7 |
| Âge du rang, plateformes mélangées | 56,914 % | 56,914 % | 7 / 3 |
| Masque **et** momentum, sans âge | 56,429 % | 56,956 % | 5 / 2 |

Le certificat gagne **0,610 point** contre TWIN, IC par mois **−3,267 à +4,545** ; il reste sous les deux témoins. 545 des 549 blocs certifient dans les deux exercices : le stress modifie au moins un âge dans 15 jours mais **aucune des 183 directions** du bras certificat. Ce n’est pas un échantillon de pannes indépendantes. Le témoin sans âge dépasse brut TWIN ; la bande exploratoire historique est +0,280 à +2,785 points, mais ce bras mélange **momentum et masque**, sans ablation du momentum ni correction de multiplicité sur six mois. Ne pas attribuer le gain au masque ni promouvoir un modèle.

Pour le rejeu, réutiliser les scripts du [rejeu ETH](../20261212_valid_erasure_eth_july_recovery/REPORT.md), son script principal sous `july_input.py`, et lancer `python check.py GEL_TWIN DOSSIER_ARCHIVE_JUILLET DOSSIER_ETH_INITIAL` depuis le cache. Heure de clôture et garde auditée. Agrégats Binance Vision CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun cas, poids, prix ni réserve ouverte.
