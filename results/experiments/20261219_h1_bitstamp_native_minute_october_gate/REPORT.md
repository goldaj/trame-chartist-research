# Minute native Bitstamp : l'agrégation reconstruit l'heure à l'identique
[Protocole](PROTOCOL.md) · [Code](gate.py) · [Agrégats](aggregate.json). Marché BTC/USD, lundi 1er octobre 2018 UTC, deux requêtes [Bitstamp](https://www.bitstamp.net/api/) bornées réussies au pas minute : **1 440 / 1 440** barres alignées, **24 heures complètes**.

Dans les **24 heures sur 24**, l’open, le plus haut, le plus bas, le close et la somme des volumes correspondent numériquement à la bougie horaire officielle du mois vérifié. Écart de volume maximal **0 BTC**. **23/23 signes interclôture** identiques entre heures consécutives du même jour ; le premier signe transfrontalier n'est pas mesuré par ce protocole.

**Ce que ça débloque :** mesurer des relations minute sur la même paire et la même place que la cible BTC/USD, au lieu de changer de devise et de marché avec l'entrée Binance. Le test ne prouve pas une archive minute sur tout 2018, ni l’heure de réception de ces barres, ni un gain de prévision. Étendre en dates bornées préspécifiées, sans inonder l’API ; couper à une réponse d'accès refusé. Ne pas confondre cette journée et la voie d'archive annuelle précédemment inaccessible.

Rejeu : `python gate.py CHEMIN_2018-10.json` depuis le dossier contenant `am.json` et `pm.json` ; deux sorties identiques. Aucun prix brut, score, modèle ou accès réserve.
