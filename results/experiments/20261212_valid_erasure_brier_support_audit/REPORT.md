# VALID : les deux scores Brier s’expliquent par neuf replis

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](METRICS.json). Les deux chiffres du candidat frais sont reproduits sur les mêmes **183 jours** avec les mêmes poids : **0,249691** après restauration ETH, **0,249547** dans le contrôle apparié J−7. Le second impose, aux deux bras, un repli vers TWIN quand le bloc courant ou le bloc d’il y a sept jours manque.

- **170** jours communs, probabilités strictement identiques.
- **4** jours sans bloc du jour, déjà en repli.
- **9** jours avec bloc courant mais sans témoin J−7 : retour à TWIN, probabilité modifiée de **0,838 point de probabilité en moyenne absolue**, **aucune direction modifiée**. La perte quadratique s’améliore sur cinq jours et se dégrade sur quatre.

Les neuf replis expliquent toute la différence de Brier ; le score de direction reste **57,039 %** dans les deux exercices. Ce changement de support ne doit pas être interprété comme une meilleure calibration du modèle, ni comme un résultat indépendant. Aucun réglage ou correctif des anciens rapports nécessaire. Même commande que le [rejeu ETH](../20261212_valid_erasure_eth_july_recovery/REPORT.md), son script renommé `july_input.py` ; agrégats Binance Vision CC BY-NC-SA 4.0, [conditions](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md). Aucun prix, prévision par cas, poids ni réserve.
