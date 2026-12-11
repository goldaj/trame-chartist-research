# Le retour A–B–A est absent du premier rejeu BitMEX à la minute

La [frontière synthétique A–B–A](../20261211_gram_funding_return_loop/REPORT.md) est rejouée sans cible sur les [journées épinglées 2019 et 2021](../20261211_world_bitmex_funding_receipt/REPORT.md). Signe du taux prévu moins le taux affiché, lecture de la dernière réception strictement antérieure à la minute, âge maximal deux minutes, garde de 60 s au changement d'échéance, remise à zéro sur trou ou basculement. Comparer à un retard d'une minute sur le **même masque** d'origines. Test d'invariance des préfixes. Ce garde-fou est une approximation sur le ticker, pas un remplacement de la resynchronisation entre champs [établie sur les messages natifs](../20261211_world_bitmex_native_updates/REPORT.md).

Sur **2 852 minutes communes**, aucun token A–B–A frais ne se ferme. Le témoin retardé en ferme un, sur une échéance en 2021. Seuls **6 signes** diffèrent entre frais et retardé. Le premier rejeu ne justifie donc aucun entraînement à cette résolution. L'absence de frontière sur deux jours n'est pas une loi de marché ; avant d'étendre, chercher un découpage plus fréquent dont la présence ne dépend pas du retard seul. Ni score BTC, ni ajout au compteur des grammaires validées.

Rejouer `python run.py cache/*.csv.gz` sur les deux captures épinglées, aucun résultat par cas redistribué.
