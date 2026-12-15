# GRAM — Décrire les signes possibles sans trancher les ex æquo arbitrairement

**4 662** configurations fictives (2–5 transactions, 3 niveaux, toutes les partitions en horodatages). Le certificat par paires d'occurrences distinctes reproduit exactement l'énumération de tous les ordres admissibles, et ne change jamais si on inverse les lignes dans chaque groupe.

- **2 114** configurations ont un signe unique, comme avec l’intervalle min/max. Pas de nouveau gain de couverture de signe exact.
- Dans **2 548**, le premier ou le dernier prix dépend du départage au point que plusieurs signes restent possibles. Retenir un seul ordre impose un signe non démontré.
- Dans **208**, l’intervalle continu ajoute un zéro impossible. Exemple : deux prix distincts dans un seul groupe donnent une hausse ou une baisse selon l'ordre, jamais une variation nulle.

Ce token distingue donc « signe inconnu » de « zéro impossible », sans coût de permutation du chemin. Il peut servir à qualifier un champ d’entrée dont l’ordre exact n’est pas garanti, en complément de l’[audit réel Bitstamp](../20261215_world_bitstamp_market_receipt_order/REPORT.md). Il ne change ni les labels ni les métriques BTC ; aucun test de marché ici. `node check.js`. [Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](metrics.json).
