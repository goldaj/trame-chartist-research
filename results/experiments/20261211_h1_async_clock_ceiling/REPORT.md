# H+1 : plafond d’une correction limitée aux sorties de la grammaire à deux horloges

[Protocole avant calcul](PROTOCOL.md) · [Code](check.py) · [Horloge et grammaire](../20261211_gram_async_excursion/REPORT.md). CUT épinglé à **55,714 %** sur **43 800 origines**. Prévision strictement positive si q > prior comme d'habitude. Aucun ajustement, et BTC strictement pré-2022.

| Heures admissibles par émission | Origines | Erreurs CUT réparables en théorie | Plafond sur l'ensemble |
|---|---:|---:|---:|
| Émission seulement | 743 (1,70 %) | 302 | **56,405 %** |
| Les six premières heures | 4 458 (10,18 %) | 1 965 | **60,199 %** |

Ces plafonds utilisent les réponses à des fins d'audit, pas pour décider en temps réel. Dans la fenêtre de six heures, il faudrait récupérer au moins **95,56 % du gain pondéré maximal** sans nouvelle erreur pour atteindre le seuil. Aucun score modèle n'est annoncé. Ce résultat exclut une correction unique déclenchée à l'émission pour atteindre seule 60 % ; étendre à six heures ne laisse qu'une marge théorique infime. Ce plafond ne s'applique pas à une grammaire active sur d'autres heures ou combinée à d'autres sources. Aucun ordre, prix détaillé ou modification de compte.

Rejeu : `PYTHONPATH=. python results/experiments/20261211_h1_async_clock_ceiling/check.py results/experiments/20261211_gram_async_excursion/check.py FICHIER_GBTC_BORNE`.