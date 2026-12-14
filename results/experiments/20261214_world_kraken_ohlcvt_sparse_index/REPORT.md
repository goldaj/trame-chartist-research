# WORLD : catalogue Kraken vérifié sans télécharger l’archive complète

La [documentation officielle Kraken](https://support.kraken.com/articles/360047124832-downloadable-historical-ohlcvt-open-high-low-close-volume-trades-data?mode=consumerapp) fournit cinq parties binaires du ZIP OHLCVT, avec des bougies à 60 min pour les paires de son marché. Les dates vont au-delà du périmètre TRAME : cette sonde n’a lu que les métadonnées ZIP, aucun enregistrement de prix. La partie 04 répond avec HTTP 206. Sur deux lectures bornées à 131 072 octets et 852 374 octets, le pied ZIP64 indique un répertoire à l’offset global 9 545 701 154 ; le catalogue reconstruit comporte 12 352 noms d'entrées.

| Membre public | Offset ZIP | Taille compressée (octets) |
|---|---:|---:|
| ETHUSD_60.csv | 2667944798 | 2362224 |
| ETHXBT_60.csv | 2744943260 | 2069370 |
| XBTUSD_60.csv | 8405177716 | 2569361 |

**Conclusion :** l’accès aux seuls membres horaires semble réalisable sans transférer l’intégralité. La distance globale de la partie 04 est déduite du locator ZIP64 ; avant d’utiliser un membre, vérifier les parties correspondantes et le nom dans son en-tête local, limiter le flux décompressé aux dates antérieures au 1er janvier 2022, vérifier schéma/les trous et calculer un hash de ce préfixe. Si la lecture est tronquée volontairement, ne pas annoncer un CRC ZIP complet. La partie 00 n’a pas répondu au HEAD dans le délai ; les deux membres ETH n’ont encore livré aucune bougie. La paire native Kraken et l’ancien Binance ne seront pas fusionnés comme une même source. Pas de test directionnel ni d’ouverture de la réserve. [Métadonnées vérifiées](index.json).
