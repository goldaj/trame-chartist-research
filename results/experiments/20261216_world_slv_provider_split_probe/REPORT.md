# WORLD — Pas de cours SLV admissibles dans les trois sondes historiques

Fenêtre préspécifiée pour qualifier les deux unités autour du fractionnement : **21–28 juillet 2008**, SLV journalier seulement, pas de requête de cours 2022–26. Référence primaire à déceler : [clôture du 23 juillet](../20261216_world_slv_split_anchor/REPORT.md), 171,90 USD par ancienne part, ou 17,19 après application du ratio 10:1.

| Source sondée | Retour depuis le cloud | Admission |
|---|---|---|
| Stooq, export journalier `slv.us` | HTTP 200, 796 octets, document HTML de vérification navigateur | Rejet : aucun CSV reçu, le statut 200 ne vaut pas donnée |
| Yahoo Finance, chart SLV | HTTP 429, 23 octets | Rejet : requête limitée, rien à parser |
| Nasdaq, historique SLV | HTTP 503, 85 octets | Rejet : connexion réinitialisée côté amont |
| [MarketParquet, description fournisseur](https://marketparquet.com/data/etfs/slv) | Série split-adjusted annoncée depuis le 28 avril 2006; historique complet commercial | Non acquis, aucune ligne ancienne inspectée ni prix payé |

Les trois premières réponses ne démontrent pas que les fournisseurs n’ont pas l’historique. Elles démontrent l’échec de ces routes et empêchent de calculer la prise en compte du split ou de diffuser un résultat marché. Ne pas prendre de prix du fixing pour reconstituer la clôture du fonds, ne pas acquérir une offre payante, et ne pas répéter les trois requêtes à chaque cycle. La qualification peut reprendre si une archive de marché ancienne est déjà autorisée ou si un export sans barrière existe. Aucun entraînement.
