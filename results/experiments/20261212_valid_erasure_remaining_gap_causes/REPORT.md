# J+1 : trois jours de trous synchrones ETH/PAXG, un jour de bord

[Protocole](PROTOCOL.md) · [Code](check.py). Le diagnostic sans labels retrouve exactement les **179/183 jours** admis après [récupération d’ETH juillet](../20261212_valid_erasure_eth_july_recovery/REPORT.md).

- **Un jour au bord du rejeu** : 23 paquets ne sont pas inclus dans le semestre parce que le parseur est redémarré à sa frontière. Les trois sources existent pour ces paquets. En considérant uniquement l’admission, sans changer l’algorithme, la couverture pourrait être **180/183 (98,36 %)** avec ce passé.
- **Trois jours ont de vraies lacunes dans le cache d’entrée** : 8 paquets sans bougie courante et 3 sans bougie précédente, **aux mêmes 11 heures et pour les mêmes causes** sur ETH et PAXG, deux actifs de la même plateforme. Aucun de ces 11 rejets sur Bitstamp BTC, aucun par volume nul ou non fini. Les 3 antécédents manquants empêchent une seconde lecture même quand la bougie courante existe.
- Le caractère synchronisé ne prouve pas une panne de marché : distinguer maintenance officielle, archive incomplète et réception réelle avant d’essayer un autre fournisseur. Pour tolérer une perte de plateforme en direct, il faudrait changer la règle de données manquantes et créer une nouvelle variante, pas décrire le candidat actuel comme résistant aux pannes.

Rejeu : avec les dépendances du [code July](../20261212_valid_erasure_eth_july_recovery/check.py) (le copier comme `july_input.py`), `python check.py DOSSIER_ARCHIVE_JUILLET DOSSIER_ETH_INITIAL DOSSIER_PAXG`. Aucun prix, horaire des cas, modèle, label ou score nouveau publié ; réserve fermée.
