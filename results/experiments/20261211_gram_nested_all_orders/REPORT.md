# GRAM · Sans ordre imposé, deux ouvertures peuvent fermer le paquet

Ouvrir A et B ensemble, puis les fermer ensemble, donne une **frontière au second paquet** et **aucun canal extérieur certain**. A→B suivi de B→A et son miroir sont deux lectures compatibles. Maintenir les états possibles évite d’imposer le même tie-break aux deux paquets.

Sur **59 049** mots synthétiques, **4 329** ferment ; **2 365** de ces fermetures restent neutres sur le canal extérieur. Il y a **4 287** fermetures absentes du témoin qui écarte les simultanéités, et 20 seulement chez ce témoin. Le témoin, recalculé dans le même parseur à invalidation par paquet, ferme 62 fois (pas les 64 du parseur précédent, dont la réinitialisation était par événement). Invariance à l’échange des canaux et absence de redécoupage futur vérifiées. Ces comptes ne valent pas comme performance BTC.

Deux relectures via le même JavaScript ; reproductible par `node research/trame_parallel/gram_nested_all_orders.js`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).