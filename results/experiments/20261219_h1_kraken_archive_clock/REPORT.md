# Kraken : ne pas confondre intervalle sans échange et bougie non clôturée

| Source officielle | Sémantique vérifiée | Décision TRAME |
|---|---|---|
| [Archive Kraken OHLCVT](https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data) | Les fichiers contiennent uniquement des intervalles avec transactions ; une minute absente de **l'archive intacte** ne correspond pas à une bougie imputée. Le paquet complet couvre aussi la réserve, et la page consultée ne fournit que des quarts récents séparés. | Aucun téléchargement ; pas de lot 2018/19 borné qualifié. Conserver un état distinct si l'intégrité de la livraison est inconnue. |
| [API Kraken OHLC](https://docs.kraken.com/api-reference/market-data/get-ohlc-data) | Jusqu'à 720 entrées finalisées récentes ; la dernière entrée est encore en cours, même avec un paramètre `since`. Les données plus anciennes restent hors de cette route. | Ni source d'archives 2018/19 ni preuve de disponibilité historique. Écarter la dernière barre d'une hypothétique collecte en direct. |

Le [test antérieur des transactions Kraken anciennes](../20261209_s3r_exotic_krakenearly/REPORT.md) couvrait une autre route et ne valide pas toute l'archive. Kraken BTC/USD serait seulement une covariable ou un témoin multi-places, pas une substitution aux étiquettes Bitstamp. Licence de republication des prix non attestée dans l'audit. [Protocole](PROTOCOL.md). Aucun prix lu, aucun score, réserve fermée.
