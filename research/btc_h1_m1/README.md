# BTC historique — voies privée et publique

Deux voies coexistent, sans équivalence automatique des cohortes.

- **Privée** : [release BTC historique épinglée](https://github.com/goldaj/btc-historical-data/releases/tag/btcusd-bitstamp-2010-2026-reference-v1), D1 indicatif 2010–2011, OHLCV dès 2011H2, H1/M1 dès 2012. Authentification GitHub CLI requise pour acquisition. Lecteurs `release_store.py`, `daily.py`, `stream.py`.
- **Publique** : [notice d'import](../data/PUBLIC_DATA_README_20261026.md), D1 versionné 2012–2026H1 ; H1/M1 via archives publiques épinglées. Utilisée pour les expériences S3 récentes. Cohorte distincte de la version D1 privée complète.

Cache configurable par TRAME_BTC_CACHE_DIR. Les commandes historiques et leurs préconditions sont conservées dans [l'ancienne notice](../../docs/archive/2026-10/BTC-private-original.md). Ne pas les lancer durant la pause. La CI globale utilise des fixtures, ne télécharge pas de données. Ne jamais fabriquer OHLCV pour la période indicative ni publier de corpus privé. Le contrôle d'identité renforcé est au backlog, pas implémenté par la maintenance actuelle.

[État de la recherche](../../docs/STATUS.md), [résultats](../../results/README.md).
